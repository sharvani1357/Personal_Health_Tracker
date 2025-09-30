from src.config import supabase

class HealthMetricsDAO:
    TABLE_NAME = "health_metrics"

    def add_record(self, user_id, weight, bmi, date):
        data = {
            "user_id": user_id,
            "weight_kg": weight,
            "bmi": bmi,
            "metric_date": date
        }
        return supabase.table(self.TABLE_NAME).insert(data).execute()

    def get_records(self, user_id):
        response = supabase.table(self.TABLE_NAME).select("*").eq("user_id", user_id).execute()
        return response.data

    def update_record(self, metric_id, **fields):
        return supabase.table(self.TABLE_NAME).update(fields).eq("metric_id", metric_id).execute()

    def delete_record(self, metric_id):
        return supabase.table(self.TABLE_NAME).delete().eq("metric_id", metric_id).execute()
