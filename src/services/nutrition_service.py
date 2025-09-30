from src.dao.nutrition_dao import NutritionDAO

class NutritionService:
    def __init__(self, user_id):
        self.user_id = user_id
        self.dao = NutritionDAO()

    def add_record(self, meal_name, calories, date=None):
        self.dao.add_record(self.user_id, meal_name, calories, date)

    def view_records(self):
        return self.dao.get_records(self.user_id)

    def update_record(self, nutrition_id, meal_name=None, calories=None, date=None):
        data = {}
        if meal_name is not None:
            data["meal_name"] = meal_name
        if calories is not None:
            data["calories"] = calories
        if date is not None:
            data["meal_date"] = date
        self.dao.update_record(nutrition_id, data)

    def delete_record(self, nutrition_id):
        self.dao.delete_record(nutrition_id)
