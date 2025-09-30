from src.config import supabase

class ActivityDAO:
    TABLE_NAME = "activities"

    def add_record(self, user_id, name, duration, calories, date):
        data = {
            "user_id": user_id,
            "activity_name": name,
            "duration_minutes": duration,
            "calories_burned": calories,
            "activity_date": date
        }
        return supabase.table(self.TABLE_NAME).insert(data).execute()

    def get_records(self, user_id):
        response = supabase.table(self.TABLE_NAME).select("*").eq("user_id", user_id).execute()
        return response.data

    def update_record(self, activity_id, **fields):
        return supabase.table(self.TABLE_NAME).update(fields).eq("activity_id", activity_id).execute()

    def delete_record(self, activity_id):
        return supabase.table(self.TABLE_NAME).delete().eq("activity_id", activity_id).execute()
