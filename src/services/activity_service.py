from src.dao.activity_dao import ActivityDAO

class ActivityService:
    def __init__(self, user_id):
        self.user_id = user_id
        self.dao = ActivityDAO()

    def add_activity(self, name, duration, calories, date):
        return self.dao.add_record(self.user_id, name, duration, calories, date)

    def view_activities(self):
        return self.dao.get_records(self.user_id)

    def update_activity(self, activity_id, **fields):
        return self.dao.update_record(activity_id, **fields)

    def delete_activity(self, activity_id):
        return self.dao.delete_record(activity_id)
