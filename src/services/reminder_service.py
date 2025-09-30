# src/services/reminder_service.py

from src.config import supabase
from datetime import datetime

class ReminderService:
    TABLE_NAME = "reminders"

    def __init__(self, user_id: int):
        self.user_id = user_id

    def add_record(self, module: str, message: str, reminder_time: str):
        if not reminder_time:
            reminder_time = datetime.now().strftime("%Y-%m-%d %H:%M")
        data = {
            "user_id": self.user_id,
            "module": module,
            "message": message,
            "reminder_time": reminder_time,
            "status": "PENDING"
        }
        supabase.table(self.TABLE_NAME).insert(data).execute()

    def view_records(self):
        response = supabase.table(self.TABLE_NAME).select("*").eq("user_id", self.user_id).execute()
        return response.data

    def update_record(self, reminder_id: int, module: str = None, message: str = None, reminder_time: str = None, status: str = None):
        data = {}
        if module is not None:
            data["module"] = module
        if message is not None:
            data["message"] = message
        if reminder_time is not None:
            data["reminder_time"] = reminder_time
        if status is not None:
            data["status"] = status
        if data:
            supabase.table(self.TABLE_NAME).update(data).eq("reminder_id", reminder_id).execute()

    def delete_record(self, reminder_id: int):
        supabase.table(self.TABLE_NAME).delete().eq("reminder_id", reminder_id).execute()
