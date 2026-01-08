import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

class Settings:
    # Environment
    ENV: str = os.getenv("ENV", "dev")
    BASE_URL: str = os.getenv("BASE_URL")

    # Twilio
    TWILIO_ACCOUNT_SID: str = os.getenv("TWILIO_ACCOUNT_SID")
    TWILIO_AUTH_TOKEN: str = os.getenv("TWILIO_AUTH_TOKEN")
    TWILIO_PHONE_NUMBER: str = os.getenv("TWILIO_PHONE_NUMBER")

    # OpenRouter (MVP only)
    OPENROUTER_API_KEY: str = os.getenv("OPEN_ROUTER_API_KEY")
    OPENROUTER_MODEL: str = os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")

    # Database
    MONGODB_URI: str = os.getenv("MONGODB_URI")

    def validate(self):
        required = {
            "BASE_URL": self.BASE_URL,
            "TWILIO_ACCOUNT_SID": self.TWILIO_ACCOUNT_SID,
            "TWILIO_AUTH_TOKEN": self.TWILIO_AUTH_TOKEN,
            "TWILIO_PHONE_NUMBER": self.TWILIO_PHONE_NUMBER,
            "OPEN_ROUTER_API_KEY": self.OPENROUTER_API_KEY,
            "MONGODB_URI": self.MONGODB_URI,
        }

        missing = [key for key, value in required.items() if not value]

        if missing:
            raise RuntimeError(
                f"❌ Missing required environment variables: {', '.join(missing)}"
            )

# Singleton settings instance
settings = Settings()
settings.validate()
