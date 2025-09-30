from src.dao.sleep_dao import SleepDAO

class SleepService:
    def __init__(self, user_id):
        self.user_id = user_id
        self.dao = SleepDAO()

    def add_record(self, sleep_start, sleep_end):
        self.dao.add_record(self.user_id, sleep_start, sleep_end)

    def view_records(self):
        return self.dao.get_records(self.user_id)

    def update_record(self, sleep_id, sleep_start=None, sleep_end=None):
        data = {}
        if sleep_start is not None:
            data["sleep_start"] = sleep_start
        if sleep_end is not None:
            data["sleep_end"] = sleep_end
        if sleep_start is not None and sleep_end is not None:
            # calculate duration in minutes
            from datetime import datetime
            start = datetime.fromisoformat(sleep_start)
            end = datetime.fromisoformat(sleep_end)
            duration = int((end - start).total_seconds() // 60)
            data["sleep_duration"] = duration
        self.dao.update_record(sleep_id, data)

    def delete_record(self, sleep_id):
        self.dao.delete_record(sleep_id)
