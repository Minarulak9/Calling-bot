from enum import Enum
from typing import Dict, Optional


class CallStep(str, Enum):
    START = "START"
    PERMISSION = "PERMISSION"
    PITCH = "PITCH"
    ASK_CALLBACK_TIME = "ASK_CALLBACK_TIME"
    END = "END"


PROMPTS: Dict[CallStep, str] = {
    CallStep.PERMISSION: (
        "Hello, this is an automated call from Pritesh company. "
        "We are currently testing our calling assistant. "
        "Is this a good time to talk right now? "
        "Please say yes or no."
    ),
    CallStep.PITCH: (
        "Great. We help businesses automate customer calls and generate leads efficiently. "
        "Would you like to hear more, or should we schedule a callback?"
    ),
    CallStep.ASK_CALLBACK_TIME: (
        "Sure. When would be a good time to call you back?"
    ),
    CallStep.END: (
        "Thank you for your time. Have a great day."
    ),
}


def get_next_step(
    current_step: CallStep,
    intent: Optional[str] = None
) -> CallStep:

    if current_step == CallStep.START:
        return CallStep.PERMISSION

    if current_step == CallStep.PERMISSION:
        if intent == "yes":
            return CallStep.PITCH
        else:
            return CallStep.ASK_CALLBACK_TIME

    if current_step == CallStep.PITCH:
        if intent == "yes":
            return CallStep.END
        else:
            return CallStep.ASK_CALLBACK_TIME

    if current_step == CallStep.ASK_CALLBACK_TIME:
        return CallStep.END

    return CallStep.END


def is_gather_step(step: CallStep) -> bool:
    return step in {
        CallStep.PERMISSION,
        CallStep.PITCH,
        CallStep.ASK_CALLBACK_TIME,
    }
