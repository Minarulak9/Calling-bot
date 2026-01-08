from twilio.rest import Client
from app.config import settings

def make_call(to_number: str):
    client = Client(
        settings.TWILIO_ACCOUNT_SID,
        settings.TWILIO_AUTH_TOKEN
    )

    call = client.calls.create(
        to=to_number,
        from_=settings.TWILIO_PHONE_NUMBER,
        url=f"{settings.BASE_URL}/voice/start",
        method="POST"
    )

    print(f"📞 Calling {to_number}")
    print(f"Call SID: {call.sid}")

if __name__ == "__main__":
    # Your personal number
    make_call("+918544685939")
