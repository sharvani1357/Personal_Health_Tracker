from src.config import supabase

class NutritionDAO:
    TABLE_NAME = "nutrition"

    def add_record(self, user_id, meal_name, calories, date=None):
        data = {
            "user_id": user_id,
            "meal_name": meal_name,
            "calories": calories,
        }
        if date:
            data["meal_date"] = date
        return supabase.table(self.TABLE_NAME).insert(data).execute()

    def get_records(self, user_id):
        response = supabase.table(self.TABLE_NAME).select("*").eq("user_id", user_id).execute()
        return response.data

    def update_record(self, nutrition_id, data):
        return supabase.table(self.TABLE_NAME).update(data).eq("nutrition_id", nutrition_id).execute()

    def delete_record(self, nutrition_id):
        return supabase.table(self.TABLE_NAME).delete().eq("nutrition_id", nutrition_id).execute()
