from fastapi import APIRouter, Request
from fastapi.responses import Response
from twilio.twiml.voice_response import VoiceResponse, Gather
from datetime import datetime

from app.call_flow import CallStep, PROMPTS, get_next_step, is_gather_step
from app.llm import parse_user_input
from app.db import call_sessions, leads, opt_out_numbers

router = APIRouter()


def get_or_create_session(call_sid: str, phone: str):
    session = call_sessions.find_one({"call_sid": call_sid})
    if session:
        return session

    session = {
        "call_sid": call_sid,
        "phone": phone,
        "step": CallStep.START,
        "answers": {},
        "status": "in_progress",
        "started_at": datetime.utcnow(),
    }
    call_sessions.insert_one(session)
    return session


@router.post("/start")
async def voice_start(request: Request):
    form = await request.form()
    call_sid = form.get("CallSid")
    phone = form.get("From")

    get_or_create_session(call_sid, phone)

    vr = VoiceResponse()

    # Move directly to PERMISSION step
    call_sessions.update_one(
        {"call_sid": call_sid},
        {"$set": {"step": CallStep.PERMISSION}},
    )

    vr.say(PROMPTS[CallStep.PERMISSION])

    gather = Gather(
        input="speech",
        timeout=6,
        speechTimeout="auto",
        action="/voice/input",
        method="POST",
    )
    vr.append(gather)

    return Response(content=str(vr), media_type="application/xml")


@router.post("/input")
async def voice_input(request: Request):
    form = await request.form()
    call_sid = form.get("CallSid")
    phone = form.get("From")
    speech = (form.get("SpeechResult") or "").strip()

    session = call_sessions.find_one({"call_sid": call_sid})
    vr = VoiceResponse()

    if not session:
        vr.say("Sorry, something went wrong. Goodbye.")
        vr.hangup()
        return Response(content=str(vr), media_type="application/xml")

    # Opt-out handling
    if speech.lower() in {"stop", "unsubscribe"}:
        opt_out_numbers.insert_one({
            "phone": phone,
            "created_at": datetime.utcnow()
        })
        vr.say("You have been opted out. Goodbye.")
        vr.hangup()
        return Response(content=str(vr), media_type="application/xml")

    parsed = parse_user_input(speech)

    if not parsed:
        vr.say("Sorry, I could not understand that. We will call you later.")
        vr.hangup()
        return Response(content=str(vr), media_type="application/xml")

    intent = parsed.get("intent")
    slots = parsed.get("slots", {})

    current_step = CallStep(session["step"])
    next_step = get_next_step(current_step, intent=intent)

    # Save callback time if provided
    if "callback_time" in slots:
        call_sessions.update_one(
            {"call_sid": call_sid},
            {"$set": {"answers.callback_time": slots["callback_time"]}},
        )
        leads.insert_one({
            "phone": phone,
            "callback_time": slots["callback_time"],
            "source": "ai_call",
            "created_at": datetime.utcnow(),
        })

    call_sessions.update_one(
        {"call_sid": call_sid},
        {"$set": {"step": next_step}},
    )

    vr.say(PROMPTS[next_step])

    if next_step == CallStep.END:
        vr.hangup()
        call_sessions.update_one(
            {"call_sid": call_sid},
            {"$set": {"status": "completed", "ended_at": datetime.utcnow()}},
        )
        return Response(content=str(vr), media_type="application/xml")

    if is_gather_step(next_step):
        gather = Gather(
            input="speech",
            timeout=6,
            speechTimeout="auto",
            action="/voice/input",
            method="POST",
        )
        vr.append(gather)

    return Response(content=str(vr), media_type="application/xml")
