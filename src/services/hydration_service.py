from src.dao.hydration_dao import HydrationDAO

class HydrationService:
    def __init__(self, user_id):
        self.user_id = user_id
        self.dao = HydrationDAO()

    def add_record(self, water_intake_ml, date=None):
        self.dao.add_record(self.user_id, water_intake_ml, date)

    def view_records(self):
        return self.dao.get_records(self.user_id)

    def update_record(self, hydration_id, water_intake_ml=None, date=None):
        data = {}
        if water_intake_ml is not None:
            data["water_intake_ml"] = water_intake_ml
        if date is not None:
            data["intake_date"] = date
        self.dao.update_record(hydration_id, data)

    def delete_record(self, hydration_id):
        self.dao.delete_record(hydration_id)
