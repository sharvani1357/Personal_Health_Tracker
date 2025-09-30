from src.services.activity_service import ActivityService
from src.services.nutrition_service import NutritionService
from src.services.hydration_service import HydrationService
from src.services.sleep_service import SleepService
from src.services.health_metrics_service import HealthMetricsService
from src.services.reminder_service import ReminderService
from src.services.report_service import ReportService

USER_ID = 1  # Default user for testing

def main_menu():
    while True:
        print("\n=== Personal Health Tracker ===")
        print("1. Physical Activity")
        print("2. Nutrition")
        print("3. Hydration")
        print("4. Sleep")
        print("5. Health Metrics")
        print("6. Reminder")
        print("7. Reports & Analytics")
        print("0. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            activity_menu()
        elif choice == "2":
            nutrition_menu()
        elif choice == "3":
            hydration_menu()
        elif choice == "4":
            sleep_menu()
        elif choice == "5":
            metrics_menu()
        elif choice == "6":
            reminder_menu()
        elif choice == "7":
            reports_menu()
        elif choice == "0":
            break
        else:
            print("Invalid choice. Try again.")

# ------------------- Activity Menu -------------------
def activity_menu():
    service = ActivityService(USER_ID)
    while True:
        print("\n--- Physical Activity ---")
        print("1. Add Activity")
        print("2. View Activities")
        print("3. Update Activity")
        print("4. Delete Activity")
        print("0. Back")
        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Activity name: ")
            duration = int(input("Duration (minutes): "))
            calories = int(input("Calories burned: "))
            date = input("Date (YYYY-MM-DD, leave blank for today): ")
            date = date if date else None
            service.add_record(name, duration, calories, date)
            print("Activity added!")
        elif choice == "2":
            activities = service.view_records()
            for a in activities:
                print(a)
        elif choice == "3":
            activity_id = int(input("Enter activity ID to update: "))
            name = input("New name (leave blank to skip): ")
            duration = input("New duration (leave blank to skip): ")
            duration = int(duration) if duration else None
            calories = input("New calories (leave blank to skip): ")
            calories = int(calories) if calories else None
            date = input("New date (YYYY-MM-DD, leave blank to skip): ")
            date = date if date else None
            service.update_record(activity_id, name, duration, calories, date)
            print("Activity updated!")
        elif choice == "4":
            activity_id = int(input("Enter activity ID to delete: "))
            service.delete_record(activity_id)
            print("Activity deleted!")
        elif choice == "0":
            break
        else:
            print("Invalid choice. Try again.")

# ------------------- Nutrition Menu -------------------
def nutrition_menu():
    service = NutritionService(USER_ID)
    while True:
        print("\n--- Nutrition ---")
        print("1. Add Meal")
        print("2. View Meals")
        print("3. Update Meal")
        print("4. Delete Meal")
        print("0. Back")
        choice = input("Enter choice: ")

        if choice == "1":
            meal_name = input("Meal name: ")
            calories = int(input("Calories: "))
            date = input("Meal date (YYYY-MM-DD, leave blank for today): ")
            date = date if date else None
            service.add_record(meal_name, calories, date)
            print("Meal added!")
        elif choice == "2":
            meals = service.view_records()
            for meal in meals:
                print(meal)
        elif choice == "3":
            nutrition_id = int(input("Enter meal ID to update: "))
            meal_name = input("New meal name (leave blank to skip): ")
            calories = input("New calories (leave blank to skip): ")
            calories = int(calories) if calories else None
            date = input("New date (YYYY-MM-DD, leave blank to skip): ")
            date = date if date else None
            service.update_record(nutrition_id, meal_name, calories, date)
            print("Meal updated!")
        elif choice == "4":
            nutrition_id = int(input("Enter meal ID to delete: "))
            service.delete_record(nutrition_id)
            print("Meal deleted!")
        elif choice == "0":
            break
        else:
            print("Invalid choice. Try again.")

# ------------------- Hydration Menu -------------------
def hydration_menu():
    service = HydrationService(USER_ID)
    while True:
        print("\n--- Hydration ---")
        print("1. Add Water Intake")
        print("2. View Intake")
        print("3. Update Intake")
        print("4. Delete Intake")
        print("0. Back")
        choice = input("Enter choice: ")

        if choice == "1":
            amount = int(input("Water intake (ml): "))
            date = input("Date (YYYY-MM-DD, leave blank for today): ")
            date = date if date else None
            service.add_record(amount, date)
            print("Water intake added!")
        elif choice == "2":
            records = service.view_records()
            for r in records:
                print(r)
        elif choice == "3":
            hydration_id = int(input("Enter intake ID to update: "))
            amount = input("New water intake (ml, leave blank to skip): ")
            amount = int(amount) if amount else None
            date = input("New date (YYYY-MM-DD, leave blank to skip): ")
            date = date if date else None
            service.update_record(hydration_id, amount, date)
            print("Intake updated!")
        elif choice == "4":
            hydration_id = int(input("Enter intake ID to delete: "))
            service.delete_record(hydration_id)
            print("Intake deleted!")
        elif choice == "0":
            break
        else:
            print("Invalid choice. Try again.")

# ------------------- Sleep Menu -------------------
def sleep_menu():
    service = SleepService(USER_ID)
    while True:
        print("\n--- Sleep ---")
        print("1. Add Sleep Record")
        print("2. View Sleep Records")
        print("3. Update Sleep Record")
        print("4. Delete Sleep Record")
        print("0. Back")
        choice = input("Enter choice: ")

        if choice == "1":
            start = input("Sleep start (YYYY-MM-DD HH:MM): ")
            end = input("Sleep end (YYYY-MM-DD HH:MM): ")
            service.add_record(start, end)
            print("Sleep record added!")
        elif choice == "2":
            records = service.view_records()
            for r in records:
                print(r)
        elif choice == "3":
            sleep_id = int(input("Enter sleep ID to update: "))
            start = input("New start (leave blank to skip): ")
            end = input("New end (leave blank to skip): ")
            service.update_record(sleep_id, start, end)
            print("Sleep record updated!")
        elif choice == "4":
            sleep_id = int(input("Enter sleep ID to delete: "))
            service.delete_record(sleep_id)
            print("Sleep record deleted!")
        elif choice == "0":
            break
        else:
            print("Invalid choice. Try again.")

# ------------------- Health Metrics Menu -------------------
def metrics_menu():
    service = HealthMetricsService(USER_ID)
    while True:
        print("\n--- Health Metrics ---")
        print("1. Add Metric")
        print("2. View Metrics")
        print("3. Update Metric")
        print("4. Delete Metric")
        print("0. Back")
        choice = input("Enter choice: ")

        if choice == "1":
            weight = float(input("Weight (kg): "))
            bmi = float(input("BMI: "))
            date = input("Metric date (YYYY-MM-DD, leave blank for today): ")
            date = date if date else None
            service.add_record(weight, bmi, date)
            print("Metric added!")
        elif choice == "2":
            metrics = service.view_records()
            for m in metrics:
                print(m)
        elif choice == "3":
            metric_id = int(input("Enter metric ID to update: "))
            weight = input("New weight (leave blank to skip): ")
            weight = float(weight) if weight else None
            bmi = input("New BMI (leave blank to skip): ")
            bmi = float(bmi) if bmi else None
            date = input("New date (YYYY-MM-DD, leave blank to skip): ")
            date = date if date else None
            service.update_record(metric_id, weight, bmi, date)
            print("Metric updated!")
        elif choice == "4":
            metric_id = int(input("Enter metric ID to delete: "))
            service.delete_record(metric_id)
            print("Metric deleted!")
        elif choice == "0":
            break
        else:
            print("Invalid choice. Try again.")

# ------------------- Reminder Menu -------------------
def reminder_menu():
    service = ReminderService(USER_ID)
    while True:
        print("\n--- Reminder ---")
        print("1. Add Reminder")
        print("2. View Reminders")
        print("3. Update Reminder")
        print("4. Delete Reminder")
        print("0. Back")
        choice = input("Enter choice: ")

        if choice == "1":
            module = input("Module name: ")
            message = input("Message: ")
            date_time = input("Reminder time (YYYY-MM-DD HH:MM): ")
            service.add_record(module, message, date_time)
            print("Reminder added!")
        elif choice == "2":
            reminders = service.view_records()
            for r in reminders:
                print(r)
        elif choice == "3":
            reminder_id = int(input("Enter reminder ID to update: "))
            module = input("New module (leave blank to skip): ")
            message = input("New message (leave blank to skip): ")
            date_time = input("New reminder time (leave blank to skip): ")
            status = input("New status (leave blank to skip): ")
            service.update_record(reminder_id, module, message, date_time, status)
            print("Reminder updated!")
        elif choice == "4":
            reminder_id = int(input("Enter reminder ID to delete: "))
            service.delete_record(reminder_id)
            print("Reminder deleted!")
        elif choice == "0":
            break
        else:
            print("Invalid choice. Try again.")

# ------------------- Reports Menu -------------------
def reports_menu():
    service = ReportService()
    while True:
        print("\n--- Reports & Analytics ---")
        print("1. Generate Summary")
        print("0. Back")
        choice = input("Enter choice: ")

        if choice == "1":
            summary = service.generate_summary()
            for key, value in summary.items():
                print(f"{key}: {value}")
        elif choice == "0":
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main_menu()
