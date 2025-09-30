# src/services/report_service.py

from src.dao.activity_dao import ActivityDAO
from src.dao.nutrition_dao import NutritionDAO
from src.dao.hydration_dao import HydrationDAO
from src.dao.sleep_dao import SleepDAO
from src.dao.health_metrics_dao import HealthMetricsDAO
from src.dao.reminder_dao import ReminderDAO

USER_ID = 1  # Default user; can be replaced dynamically if needed

class ReportService:
    def __init__(self):
        self.activity_dao = ActivityDAO()
        self.nutrition_dao = NutritionDAO()
        self.hydration_dao = HydrationDAO()
        self.sleep_dao = SleepDAO()
        self.health_metrics_dao = HealthMetricsDAO()
        self.reminder_dao = ReminderDAO()

    def generate_summary(self):
        summary = {}
        # Fetch all records for the default USER_ID
        summary['activities'] = self.activity_dao.get_records(USER_ID)
        summary['meals'] = self.nutrition_dao.get_records(USER_ID)
        summary['hydration'] = self.hydration_dao.get_records(USER_ID)
        summary['sleep'] = self.sleep_dao.get_records(USER_ID)
        summary['metrics'] = self.health_metrics_dao.get_records(USER_ID)
        summary['reminders'] = self.reminder_dao.get_records(USER_ID)
        return summary
