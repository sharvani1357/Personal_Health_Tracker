# src/dao/reminder_dao.py
from supabase import create_client
from src.config import SUPABASE_URL, SUPABASE_KEY

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

class ReminderDAO:
    TABLE_NAME = "reminders"  # Correct table name

    def get_records(self, user_id):
        response = supabase.table(self.TABLE_NAME).select("*").eq("user_id", user_id).execute()
        return response.data

    def insert_record(self, data):
        supabase.table(self.TABLE_NAME).insert(data).execute()

    def update_record(self, reminder_id, data):
        supabase.table(self.TABLE_NAME).update(data).eq("reminder_id", reminder_id).execute()

    def delete_record(self, reminder_id):
        supabase.table(self.TABLE_NAME).delete().eq("reminder_id", reminder_id).execute()
