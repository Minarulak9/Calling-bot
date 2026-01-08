from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
from app.config import settings

# Create MongoDB client
try:
    client = MongoClient(settings.MONGODB_URI, serverSelectionTimeoutMS=5000)
    # Force connection check
    client.admin.command("ping")
except ConnectionFailure as e:
    raise RuntimeError(f"❌ MongoDB connection failed: {e}")

# Database
db = client["ai_calling_bot"]

# Collections (explicit for clarity)
call_sessions = db["call_sessions"]
leads = db["leads"]
opt_out_numbers = db["opt_out_numbers"]
