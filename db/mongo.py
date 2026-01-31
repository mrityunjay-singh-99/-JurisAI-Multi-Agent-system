from motor.motor_asyncio import AsyncIOMotorClient
import os

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
DB_NAME = os.getenv("DB_NAME", "agentx_db")

client = AsyncIOMotorClient(MONGO_URI)
db = client[DB_NAME]

task_collection = db.tasks
log_collection = db.logs
