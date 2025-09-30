from src.config import supabase

class HydrationDAO:
    TABLE_NAME = "hydration"

    def add_record(self, user_id, water_intake_ml, date=None):
        data = {
            "user_id": user_id,
            "water_intake_ml": water_intake_ml,
        }
        if date:
            data["intake_date"] = date
        return supabase.table(self.TABLE_NAME).insert(data).execute()

    def get_records(self, user_id):
        response = supabase.table(self.TABLE_NAME).select("*").eq("user_id", user_id).execute()
        return response.data

    def update_record(self, hydration_id, data):
        return supabase.table(self.TABLE_NAME).update(data).eq("hydration_id", hydration_id).execute()

    def delete_record(self, hydration_id):
        return supabase.table(self.TABLE_NAME).delete().eq("hydration_id", hydration_id).execute()
