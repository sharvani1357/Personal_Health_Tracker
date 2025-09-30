# src/services/health_metrics_service.py

from src.config import supabase
from datetime import datetime

class HealthMetricsService:
    TABLE_NAME = "health_metrics"

    def __init__(self, user_id: int):
        self.user_id = user_id

    def add_record(self, weight: float, bmi: float, metric_date: str = None):
        if not metric_date:
            metric_date = datetime.now().strftime("%Y-%m-%d")
        data = {
            "user_id": self.user_id,
            "weight_kg": weight,
            "bmi": bmi,
            "metric_date": metric_date
        }
        supabase.table(self.TABLE_NAME).insert(data).execute()

    def view_records(self):
        response = supabase.table(self.TABLE_NAME).select("*").eq("user_id", self.user_id).execute()
        return response.data

    def update_record(self, metric_id: int, weight: float = None, bmi: float = None, metric_date: str = None):
        data = {}
        if weight is not None:
            data["weight_kg"] = weight
        if bmi is not None:
            data["bmi"] = bmi
        if metric_date is not None:
            data["metric_date"] = metric_date
        if data:
            supabase.table(self.TABLE_NAME).update(data).eq("metric_id", metric_id).execute()

    def delete_record(self, metric_id: int):
        supabase.table(self.TABLE_NAME).delete().eq("metric_id", metric_id).execute()
