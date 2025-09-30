from src.config import supabase

class SleepDAO:
    TABLE_NAME = "sleep"

    def add_record(self, user_id, sleep_start, sleep_end):
        from datetime import datetime
        # calculate duration in minutes
        start_dt = datetime.fromisoformat(sleep_start)
        end_dt = datetime.fromisoformat(sleep_end)
        duration = int((end_dt - start_dt).total_seconds() // 60)
        data = {
            "user_id": user_id,
            "sleep_start": sleep_start,
            "sleep_end": sleep_end,
            "sleep_duration": duration
        }
        return supabase.table(self.TABLE_NAME).insert(data).execute()

    def get_records(self, user_id):
        response = supabase.table(self.TABLE_NAME).select("*").eq("user_id", user_id).execute()
        return response.data

    def update_record(self, sleep_id, data):
        return supabase.table(self.TABLE_NAME).update(data).eq("sleep_id", sleep_id).execute()

    def delete_record(self, sleep_id):
        return supabase.table(self.TABLE_NAME).delete().eq("sleep_id", sleep_id).execute()
