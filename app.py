import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from datetime import datetime, date, timedelta
import sys
import os

# Add the src directory to the path so we can import our modules
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.services.activity_service import ActivityService
from src.services.nutrition_service import NutritionService
from src.services.hydration_service import HydrationService
from src.services.sleep_service import SleepService
from src.services.health_metrics_service import HealthMetricsService
from src.services.reminder_service import ReminderService
from src.services.report_service import ReportService

# Initialize session state
if 'user_id' not in st.session_state:
    st.session_state.user_id = 1  # Default user for testing

# Page config
st.set_page_config(
    page_title="Personal Health Tracker",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 2rem;
    }
    .section-header {
        font-size: 1.5rem;
        color: #2c3e50;
        border-bottom: 2px solid #1f77b4;
        padding-bottom: 0.5rem;
        margin-bottom: 1rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    .success-message {
        background-color: #d4edda;
        color: #155724;
        padding: 0.75rem;
        border-radius: 0.25rem;
        border: 1px solid #c3e6cb;
        margin: 1rem 0;
    }
    .error-message {
        background-color: #f8d7da;
        color: #721c24;
        padding: 0.75rem;
        border-radius: 0.25rem;
        border: 1px solid #f5c6cb;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Main title
st.markdown('<h1 class="main-header">🏥 Personal Health Tracker</h1>', unsafe_allow_html=True)

# Sidebar navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Go to",
    ["Dashboard", "Physical Activity", "Nutrition", "Hydration", "Sleep", "Health Metrics", "Reminders", "Reports & Analytics"]
)

# Utility functions
def show_success_message(message):
    st.markdown(f'<div class="success-message">{message}</div>', unsafe_allow_html=True)

def show_error_message(message):
    st.markdown(f'<div class="error-message">{message}</div>', unsafe_allow_html=True)

def format_date_for_display(date_str):
    """Format date string for better display"""
    if date_str:
        try:
            dt = datetime.strptime(date_str.split('T')[0], '%Y-%m-%d')
            return dt.strftime('%B %d, %Y')
        except:
            return date_str
    return "N/A"

def create_dataframe_from_records(records, columns):
    """Create a pandas DataFrame from records"""
    if not records:
        return pd.DataFrame(columns=columns)
    return pd.DataFrame(records)

# Dashboard Page
def dashboard_page():
    st.markdown('<h2 class="section-header">📊 Health Dashboard</h2>', unsafe_allow_html=True)
    
    # Get summary data
    try:
        report_service = ReportService()
        summary = report_service.generate_summary()
        
        # Create metrics cards
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Activities", len(summary.get('activities', [])))
        
        with col2:
            st.metric("Total Meals", len(summary.get('meals', [])))
        
        with col3:
            st.metric("Hydration Records", len(summary.get('hydration', [])))
        
        with col4:
            st.metric("Sleep Records", len(summary.get('sleep', [])))
        
        # Recent activity chart
        if summary.get('activities'):
            st.subheader("Recent Activities")
            activities_df = pd.DataFrame(summary['activities'])
            if not activities_df.empty and 'activity_date' in activities_df.columns:
                # Convert date and sort
                activities_df['activity_date'] = pd.to_datetime(activities_df['activity_date'])
                activities_df = activities_df.sort_values('activity_date').tail(10)
                
                fig = px.bar(
                    activities_df, 
                    x='activity_date', 
                    y='calories_burned',
                    title="Recent Calorie Burns",
                    color='activity_name'
                )
                st.plotly_chart(fig, use_container_width=True)
        
        # Nutrition overview
        if summary.get('meals'):
            st.subheader("Nutrition Overview")
            meals_df = pd.DataFrame(summary['meals'])
            if not meals_df.empty and 'meal_date' in meals_df.columns:
                meals_df['meal_date'] = pd.to_datetime(meals_df['meal_date'])
                daily_calories = meals_df.groupby(meals_df['meal_date'].dt.date)['calories'].sum().reset_index()
                
                fig = px.line(
                    daily_calories, 
                    x='meal_date', 
                    y='calories',
                    title="Daily Calorie Intake",
                    markers=True
                )
                st.plotly_chart(fig, use_container_width=True)
        
    except Exception as e:
        show_error_message(f"Error loading dashboard: {str(e)}")

# Physical Activity Page
def activity_page():
    st.markdown('<h2 class="section-header">🏃‍♂️ Physical Activity</h2>', unsafe_allow_html=True)
    
    activity_service = ActivityService(st.session_state.user_id)
    
    # Add new activity
    with st.expander("➕ Add New Activity", expanded=False):
        with st.form("add_activity_form"):
            col1, col2 = st.columns(2)
            with col1:
                activity_name = st.text_input("Activity Name")
                duration = st.number_input("Duration (minutes)", min_value=1, value=30)
            with col2:
                calories = st.number_input("Calories Burned", min_value=1, value=100)
                activity_date = st.date_input("Date", value=date.today())
            
            if st.form_submit_button("Add Activity"):
                try:
                    activity_service.add_activity(
                        activity_name, 
                        duration, 
                        calories, 
                        str(activity_date)
                    )
                    show_success_message("Activity added successfully!")
                    st.rerun()
                except Exception as e:
                    show_error_message(f"Error adding activity: {str(e)}")
    
    # View activities
    st.subheader("📋 Your Activities")
    try:
        activities = activity_service.view_activities()
        if activities:
            activities_df = create_dataframe_from_records(
                activities, 
                ['ID', 'Name', 'Duration', 'Calories', 'Date']
            )
            
            # Display as interactive table
            st.dataframe(activities_df, use_container_width=True)
            
            # Activity analytics
            if len(activities) > 1:
                st.subheader("📈 Activity Analytics")
                
                # Calories burned by activity type
                if 'activity_name' in activities_df.columns and 'calories_burned' in activities_df.columns:
                    activity_calories = activities_df.groupby('activity_name')['calories_burned'].sum()
                    fig_pie = px.pie(
                        values=activity_calories.values, 
                        names=activity_calories.index,
                        title="Calories Burned by Activity Type"
                    )
                    st.plotly_chart(fig_pie, use_container_width=True)
            
            # Delete activity
            st.subheader("🗑️ Manage Activities")
            activity_to_delete = st.selectbox(
                "Select activity to delete",
                options=[f"{a.get('activity_id', 'N/A')} - {a.get('activity_name', 'N/A')}" for a in activities],
                index=None,
                placeholder="Choose an activity..."
            )
            
            if activity_to_delete and st.button("Delete Selected Activity", type="secondary"):
                try:
                    activity_id = int(activity_to_delete.split(' - ')[0])
                    activity_service.delete_activity(activity_id)
                    show_success_message("Activity deleted successfully!")
                    st.rerun()
                except Exception as e:
                    show_error_message(f"Error deleting activity: {str(e)}")
        else:
            st.info("No activities recorded yet. Add your first activity above!")
            
    except Exception as e:
        show_error_message(f"Error loading activities: {str(e)}")

# Nutrition Page
def nutrition_page():
    st.markdown('<h2 class="section-header">🍎 Nutrition</h2>', unsafe_allow_html=True)
    
    nutrition_service = NutritionService(st.session_state.user_id)
    
    # Add new meal
    with st.expander("➕ Add New Meal", expanded=False):
        with st.form("add_meal_form"):
            col1, col2 = st.columns(2)
            with col1:
                meal_name = st.text_input("Meal Name")
                calories = st.number_input("Calories", min_value=1, value=200)
            with col2:
                meal_date = st.date_input("Date", value=date.today())
            
            if st.form_submit_button("Add Meal"):
                try:
                    nutrition_service.add_record(meal_name, calories, str(meal_date))
                    show_success_message("Meal added successfully!")
                    st.rerun()
                except Exception as e:
                    show_error_message(f"Error adding meal: {str(e)}")
    
    # View meals
    st.subheader("📋 Your Meals")
    try:
        meals = nutrition_service.view_records()
        if meals:
            meals_df = create_dataframe_from_records(
                meals, 
                ['ID', 'Meal', 'Calories', 'Date']
            )
            
            st.dataframe(meals_df, use_container_width=True)
            
            # Nutrition analytics
            if len(meals) > 1:
                st.subheader("📈 Nutrition Analytics")
                
                # Daily calorie trend
                if 'meal_date' in meals_df.columns and 'calories' in meals_df.columns:
                    meals_df['meal_date'] = pd.to_datetime(meals_df['meal_date'])
                    daily_calories = meals_df.groupby(meals_df['meal_date'].dt.date)['calories'].sum().reset_index()
                    
                    fig_line = px.line(
                        daily_calories, 
                        x='meal_date', 
                        y='calories',
                        title="Daily Calorie Intake Trend",
                        markers=True
                    )
                    st.plotly_chart(fig_line, use_container_width=True)
            
            # Delete meal
            st.subheader("🗑️ Manage Meals")
            meal_to_delete = st.selectbox(
                "Select meal to delete",
                options=[f"{m.get('nutrition_id', 'N/A')} - {m.get('meal_name', 'N/A')}" for m in meals],
                index=None,
                placeholder="Choose a meal..."
            )
            
            if meal_to_delete and st.button("Delete Selected Meal", type="secondary"):
                try:
                    meal_id = int(meal_to_delete.split(' - ')[0])
                    nutrition_service.delete_record(meal_id)
                    show_success_message("Meal deleted successfully!")
                    st.rerun()
                except Exception as e:
                    show_error_message(f"Error deleting meal: {str(e)}")
        else:
            st.info("No meals recorded yet. Add your first meal above!")
            
    except Exception as e:
        show_error_message(f"Error loading meals: {str(e)}")

# Hydration Page
def hydration_page():
    st.markdown('<h2 class="section-header">💧 Hydration</h2>', unsafe_allow_html=True)
    
    hydration_service = HydrationService(st.session_state.user_id)
    
    # Add new hydration record
    with st.expander("➕ Add Water Intake", expanded=False):
        with st.form("add_hydration_form"):
            col1, col2 = st.columns(2)
            with col1:
                amount = st.number_input("Water Amount (ml)", min_value=1, value=250)
            with col2:
                hydration_date = st.date_input("Date", value=date.today())
            
            if st.form_submit_button("Add Water Intake"):
                try:
                    hydration_service.add_record(amount, str(hydration_date))
                    show_success_message("Water intake recorded successfully!")
                    st.rerun()
                except Exception as e:
                    show_error_message(f"Error adding hydration record: {str(e)}")
    
    # View hydration records
    st.subheader("📋 Your Hydration Records")
    try:
        hydration_records = hydration_service.view_records()
        if hydration_records:
            hydration_df = create_dataframe_from_records(
                hydration_records, 
                ['ID', 'Amount (ml)', 'Date']
            )
            
            st.dataframe(hydration_df, use_container_width=True)
            
            # Hydration analytics
            if len(hydration_records) > 1:
                st.subheader("📈 Hydration Analytics")
                
                # Daily water intake
                if 'intake_date' in hydration_df.columns and 'water_intake_ml' in hydration_df.columns:
                    hydration_df['intake_date'] = pd.to_datetime(hydration_df['intake_date'])
                    daily_water = hydration_df.groupby(hydration_df['intake_date'].dt.date)['water_intake_ml'].sum().reset_index()
                    
                    fig = px.bar(
                        daily_water, 
                        x='intake_date', 
                        y='water_intake_ml',
                        title="Daily Water Intake",
                        labels={'water_intake_ml': 'Water (ml)', 'intake_date': 'Date'}
                    )
                    # Add recommended daily intake line
                    fig.add_hline(y=2000, line_dash="dash", line_color="red", 
                                 annotation_text="Recommended Daily Intake (2000ml)")
                    st.plotly_chart(fig, use_container_width=True)
            
            # Calculate daily average
            if 'water_intake_ml' in hydration_df.columns:
                avg_daily = hydration_df['water_intake_ml'].sum() / max(1, len(hydration_df.groupby(hydration_df['intake_date'].dt.date)))
                st.metric("Average Daily Intake", f"{avg_daily:.0f} ml")
            
            # Delete hydration record
            st.subheader("🗑️ Manage Hydration Records")
            record_to_delete = st.selectbox(
                "Select record to delete",
                options=[f"{h.get('hydration_id', 'N/A')} - {h.get('water_intake_ml', 'N/A')}ml on {format_date_for_display(str(h.get('intake_date', 'N/A')))}" for h in hydration_records],
                index=None,
                placeholder="Choose a record..."
            )
            
            if record_to_delete and st.button("Delete Selected Record", type="secondary"):
                try:
                    record_id = int(record_to_delete.split(' - ')[0])
                    hydration_service.delete_record(record_id)
                    show_success_message("Hydration record deleted successfully!")
                    st.rerun()
                except Exception as e:
                    show_error_message(f"Error deleting record: {str(e)}")
        else:
            st.info("No hydration records yet. Add your first water intake above!")
            
    except Exception as e:
        show_error_message(f"Error loading hydration records: {str(e)}")

# Sleep Page
def sleep_page():
    st.markdown('<h2 class="section-header">😴 Sleep Tracking</h2>', unsafe_allow_html=True)
    
    sleep_service = SleepService(st.session_state.user_id)
    
    # Add new sleep record
    with st.expander("➕ Add Sleep Record", expanded=False):
        with st.form("add_sleep_form"):
            col1, col2 = st.columns(2)
            with col1:
                sleep_date = st.date_input("Sleep Date", value=date.today())
                sleep_start_time = st.time_input("Sleep Start Time", value=datetime.strptime("22:00", "%H:%M").time())
            with col2:
                wake_date = st.date_input("Wake Date", value=date.today() + timedelta(days=1))
                wake_time = st.time_input("Wake Time", value=datetime.strptime("07:00", "%H:%M").time())
            
            if st.form_submit_button("Add Sleep Record"):
                try:
                    sleep_start = f"{sleep_date} {sleep_start_time}"
                    sleep_end = f"{wake_date} {wake_time}"
                    sleep_service.add_record(sleep_start, sleep_end)
                    show_success_message("Sleep record added successfully!")
                    st.rerun()
                except Exception as e:
                    show_error_message(f"Error adding sleep record: {str(e)}")
    
    # View sleep records
    st.subheader("📋 Your Sleep Records")
    try:
        sleep_records = sleep_service.view_records()
        if sleep_records:
            sleep_df = create_dataframe_from_records(
                sleep_records, 
                ['ID', 'Start Time', 'End Time', 'Duration']
            )
            
            st.dataframe(sleep_df, use_container_width=True)
            
            # Sleep analytics
            if len(sleep_records) > 1:
                st.subheader("📈 Sleep Analytics")
                
                # Calculate sleep duration for each record
                sleep_durations = []
                sleep_dates = []
                
                for record in sleep_records:
                    try:
                        start = datetime.fromisoformat(record['sleep_start'].replace('Z', '+00:00'))
                        end = datetime.fromisoformat(record['sleep_end'].replace('Z', '+00:00'))
                        duration = (end - start).total_seconds() / 3600  # Convert to hours
                        sleep_durations.append(duration)
                        sleep_dates.append(start.date())
                    except:
                        pass
                
                if sleep_durations:
                    sleep_analysis_df = pd.DataFrame({
                        'date': sleep_dates,
                        'duration_hours': sleep_durations
                    })
                    
                    # Sleep duration trend
                    fig = px.line(
                        sleep_analysis_df, 
                        x='date', 
                        y='duration_hours',
                        title="Sleep Duration Trend",
                        markers=True,
                        labels={'duration_hours': 'Hours of Sleep', 'date': 'Date'}
                    )
                    # Add recommended sleep line
                    fig.add_hline(y=8, line_dash="dash", line_color="green", 
                                 annotation_text="Recommended Sleep (8 hours)")
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Sleep statistics
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Average Sleep", f"{sum(sleep_durations)/len(sleep_durations):.1f} hours")
                    with col2:
                        st.metric("Best Sleep", f"{max(sleep_durations):.1f} hours")
                    with col3:
                        st.metric("Shortest Sleep", f"{min(sleep_durations):.1f} hours")
            
            # Delete sleep record
            st.subheader("🗑️ Manage Sleep Records")
            record_to_delete = st.selectbox(
                "Select sleep record to delete",
                options=[f"{s.get('sleep_id', 'N/A')} - {format_date_for_display(str(s.get('sleep_start', 'N/A')))}" for s in sleep_records],
                index=None,
                placeholder="Choose a record..."
            )
            
            if record_to_delete and st.button("Delete Selected Record", type="secondary"):
                try:
                    record_id = int(record_to_delete.split(' - ')[0])
                    sleep_service.delete_record(record_id)
                    show_success_message("Sleep record deleted successfully!")
                    st.rerun()
                except Exception as e:
                    show_error_message(f"Error deleting record: {str(e)}")
        else:
            st.info("No sleep records yet. Add your first sleep record above!")
            
    except Exception as e:
        show_error_message(f"Error loading sleep records: {str(e)}")

# Health Metrics Page
def health_metrics_page():
    st.markdown('<h2 class="section-header">📊 Health Metrics</h2>', unsafe_allow_html=True)
    
    metrics_service = HealthMetricsService(st.session_state.user_id)
    
    # Add new health metric
    with st.expander("➕ Add Health Metric", expanded=False):
        with st.form("add_metric_form"):
            col1, col2 = st.columns(2)
            with col1:
                weight = st.number_input("Weight (kg)", min_value=0.1, value=70.0, step=0.1)
                bmi = st.number_input("BMI", min_value=0.1, value=22.0, step=0.1)
            with col2:
                metric_date = st.date_input("Date", value=date.today())
            
            if st.form_submit_button("Add Metric"):
                try:
                    metrics_service.add_record(weight, bmi, str(metric_date))
                    show_success_message("Health metric added successfully!")
                    st.rerun()
                except Exception as e:
                    show_error_message(f"Error adding metric: {str(e)}")
    
    # View health metrics
    st.subheader("📋 Your Health Metrics")
    try:
        metrics = metrics_service.view_records()
        if metrics:
            metrics_df = create_dataframe_from_records(
                metrics, 
                ['ID', 'Weight', 'BMI', 'Date']
            )
            
            st.dataframe(metrics_df, use_container_width=True)
            
            # Health metrics analytics
            if len(metrics) > 1:
                st.subheader("📈 Health Metrics Analytics")
                
                # Weight and BMI trends
                if 'metric_date' in metrics_df.columns:
                    metrics_df['metric_date'] = pd.to_datetime(metrics_df['metric_date'])
                    metrics_df = metrics_df.sort_values('metric_date')
                    
                    # Weight trend
                    if 'weight_kg' in metrics_df.columns:
                        fig_weight = px.line(
                            metrics_df, 
                            x='metric_date', 
                            y='weight_kg',
                            title="Weight Trend",
                            markers=True,
                            labels={'weight_kg': 'Weight (kg)', 'metric_date': 'Date'}
                        )
                        st.plotly_chart(fig_weight, use_container_width=True)
                    
                    # BMI trend
                    if 'bmi' in metrics_df.columns:
                        fig_bmi = px.line(
                            metrics_df, 
                            x='metric_date', 
                            y='bmi',
                            title="BMI Trend",
                            markers=True,
                            labels={'bmi': 'BMI', 'metric_date': 'Date'}
                        )
                        # Add BMI category lines
                        fig_bmi.add_hline(y=18.5, line_dash="dash", line_color="blue", annotation_text="Underweight")
                        fig_bmi.add_hline(y=25, line_dash="dash", line_color="green", annotation_text="Normal")
                        fig_bmi.add_hline(y=30, line_dash="dash", line_color="orange", annotation_text="Overweight")
                        st.plotly_chart(fig_bmi, use_container_width=True)
            
            # Latest metrics summary
            if metrics:
                latest_metric = max(metrics, key=lambda x: x.get('metric_date', ''))
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Current Weight", f"{latest_metric.get('weight_kg', 'N/A')} kg")
                with col2:
                    st.metric("Current BMI", f"{latest_metric.get('bmi', 'N/A')}")
                with col3:
                    bmi_val = latest_metric.get('bmi', 0)
                    if bmi_val < 18.5:
                        category = "Underweight"
                    elif bmi_val < 25:
                        category = "Normal"
                    elif bmi_val < 30:
                        category = "Overweight"
                    else:
                        category = "Obese"
                    st.metric("BMI Category", category)
            
            # Delete metric
            st.subheader("🗑️ Manage Health Metrics")
            metric_to_delete = st.selectbox(
                "Select metric to delete",
                options=[f"{m.get('metric_id', 'N/A')} - {format_date_for_display(str(m.get('metric_date', 'N/A')))}" for m in metrics],
                index=None,
                placeholder="Choose a metric..."
            )
            
            if metric_to_delete and st.button("Delete Selected Metric", type="secondary"):
                try:
                    metric_id = int(metric_to_delete.split(' - ')[0])
                    metrics_service.delete_record(metric_id)
                    show_success_message("Health metric deleted successfully!")
                    st.rerun()
                except Exception as e:
                    show_error_message(f"Error deleting metric: {str(e)}")
        else:
            st.info("No health metrics recorded yet. Add your first metric above!")
            
    except Exception as e:
        show_error_message(f"Error loading health metrics: {str(e)}")

# Reminders Page
def reminders_page():
    st.markdown('<h2 class="section-header">⏰ Reminders</h2>', unsafe_allow_html=True)
    
    reminder_service = ReminderService(st.session_state.user_id)
    
    # Add new reminder
    with st.expander("➕ Add New Reminder", expanded=False):
        with st.form("add_reminder_form"):
            col1, col2 = st.columns(2)
            with col1:
                module = st.selectbox(
                    "Category", 
                    ["Activity", "Nutrition", "Hydration", "Sleep", "Health Metrics", "General"]
                )
                message = st.text_area("Reminder Message")
            with col2:
                reminder_date = st.date_input("Reminder Date", value=date.today())
                reminder_time = st.time_input("Reminder Time", value=datetime.strptime("09:00", "%H:%M").time())
            
            if st.form_submit_button("Add Reminder"):
                try:
                    reminder_datetime = f"{reminder_date} {reminder_time}"
                    reminder_service.add_record(module, message, reminder_datetime)
                    show_success_message("Reminder added successfully!")
                    st.rerun()
                except Exception as e:
                    show_error_message(f"Error adding reminder: {str(e)}")
    
    # View reminders
    st.subheader("📋 Your Reminders")
    try:
        reminders = reminder_service.view_records()
        if reminders:
            # Separate active and completed reminders
            active_reminders = [r for r in reminders if r.get('status', '').lower() != 'completed']
            completed_reminders = [r for r in reminders if r.get('status', '').lower() == 'completed']
            
            # Active reminders
            if active_reminders:
                st.subheader("🔔 Active Reminders")
                for reminder in active_reminders:
                    with st.container():
                        col1, col2, col3 = st.columns([3, 2, 1])
                        with col1:
                            st.write(f"**{reminder.get('module', 'N/A')}**: {reminder.get('message', 'N/A')}")
                        with col2:
                            st.write(f"📅 {format_date_for_display(str(reminder.get('reminder_time', 'N/A')))}")
                        with col3:
                            if st.button("Mark Complete", key=f"complete_{reminder.get('reminder_id')}"):
                                try:
                                    reminder_service.update_record(
                                        reminder['reminder_id'], 
                                        status="completed"
                                    )
                                    show_success_message("Reminder marked as completed!")
                                    st.rerun()
                                except Exception as e:
                                    show_error_message(f"Error updating reminder: {str(e)}")
                        st.divider()
            
            # Completed reminders
            if completed_reminders:
                with st.expander(f"✅ Completed Reminders ({len(completed_reminders)})"):
                    for reminder in completed_reminders:
                        st.write(f"**{reminder.get('module', 'N/A')}**: {reminder.get('message', 'N/A')} - {format_date_for_display(str(reminder.get('reminder_time', 'N/A')))}")
            
            # Delete reminder
            st.subheader("🗑️ Manage Reminders")
            reminder_to_delete = st.selectbox(
                "Select reminder to delete",
                options=[f"{r.get('reminder_id', 'N/A')} - {r.get('module', 'N/A')}: {r.get('message', 'N/A')[:30]}..." for r in reminders],
                index=None,
                placeholder="Choose a reminder..."
            )
            
            if reminder_to_delete and st.button("Delete Selected Reminder", type="secondary"):
                try:
                    reminder_id = int(reminder_to_delete.split(' - ')[0])
                    reminder_service.delete_record(reminder_id)
                    show_success_message("Reminder deleted successfully!")
                    st.rerun()
                except Exception as e:
                    show_error_message(f"Error deleting reminder: {str(e)}")
        else:
            st.info("No reminders set yet. Add your first reminder above!")
            
    except Exception as e:
        show_error_message(f"Error loading reminders: {str(e)}")

# Reports Page
def reports_page():
    st.markdown('<h2 class="section-header">📈 Reports & Analytics</h2>', unsafe_allow_html=True)
    
    try:
        report_service = ReportService()
        summary = report_service.generate_summary()
        
        # Overview metrics
        st.subheader("📊 Overview")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Activities", len(summary.get('activities', [])))
        with col2:
            st.metric("Total Meals", len(summary.get('meals', [])))
        with col3:
            st.metric("Hydration Records", len(summary.get('hydration', [])))
        with col4:
            st.metric("Sleep Records", len(summary.get('sleep', [])))
        
        # Comprehensive analytics
        st.subheader("🔍 Detailed Analytics")
        
        # Activity analysis
        if summary.get('activities'):
            st.write("### 🏃‍♂️ Activity Analysis")
            activities_df = pd.DataFrame(summary['activities'])
            
            if not activities_df.empty:
                # Total calories burned
                total_calories = activities_df['calories_burned'].sum() if 'calories_burned' in activities_df.columns else 0
                st.metric("Total Calories Burned", f"{total_calories:,}")
                
                # Most popular activity
                if 'activity_name' in activities_df.columns:
                    popular_activity = activities_df['activity_name'].mode()
                    if not popular_activity.empty:
                        st.metric("Most Popular Activity", popular_activity.iloc[0])
        
        # Nutrition analysis
        if summary.get('meals'):
            st.write("### 🍎 Nutrition Analysis")
            meals_df = pd.DataFrame(summary['meals'])
            
            if not meals_df.empty and 'calories' in meals_df.columns:
                total_calories_consumed = meals_df['calories'].sum()
                avg_daily_calories = total_calories_consumed / max(1, len(meals_df['meal_date'].unique()) if 'meal_date' in meals_df.columns else 1)
                
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("Total Calories Consumed", f"{total_calories_consumed:,}")
                with col2:
                    st.metric("Average Daily Calories", f"{avg_daily_calories:.0f}")
        
        # Health trends
        if summary.get('metrics'):
            st.write("### 📊 Health Trends")
            metrics_df = pd.DataFrame(summary['metrics'])
            
            if not metrics_df.empty:
                if 'weight_kg' in metrics_df.columns and len(metrics_df) > 1:
                    weight_change = metrics_df['weight_kg'].iloc[-1] - metrics_df['weight_kg'].iloc[0]
                    st.metric("Weight Change", f"{weight_change:+.1f} kg")
        
        # Combined insights
        st.subheader("💡 Health Insights")
        
        # Calculate net calories (consumed - burned)
        total_consumed = 0
        total_burned = 0
        
        if summary.get('meals'):
            meals_df = pd.DataFrame(summary['meals'])
            if 'calories' in meals_df.columns:
                total_consumed = meals_df['calories'].sum()
        
        if summary.get('activities'):
            activities_df = pd.DataFrame(summary['activities'])
            if 'calories_burned' in activities_df.columns:
                total_burned = activities_df['calories_burned'].sum()
        
        if total_consumed > 0 or total_burned > 0:
            net_calories = total_consumed - total_burned
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Calories Consumed", f"{total_consumed:,}")
            with col2:
                st.metric("Calories Burned", f"{total_burned:,}")
            with col3:
                st.metric("Net Calories", f"{net_calories:+,}")
                
                if net_calories > 0:
                    st.caption("🔺 Caloric surplus")
                elif net_calories < 0:
                    st.caption("🔻 Caloric deficit")
                else:
                    st.caption("⚖️ Balanced")
        
        # Export data
        st.subheader("📤 Export Data")
        if st.button("Export All Data to CSV"):
            try:
                # Create a comprehensive dataset
                export_data = {
                    'activities': summary.get('activities', []),
                    'meals': summary.get('meals', []),
                    'hydration': summary.get('hydration', []),
                    'sleep': summary.get('sleep', []),
                    'metrics': summary.get('metrics', []),
                    'reminders': summary.get('reminders', [])
                }
                
                # Convert to a format suitable for CSV export
                all_records = []
                for category, records in export_data.items():
                    for record in records:
                        record_copy = record.copy()
                        record_copy['category'] = category
                        all_records.append(record_copy)
                
                if all_records:
                    export_df = pd.DataFrame(all_records)
                    csv = export_df.to_csv(index=False)
                    st.download_button(
                        label="Download CSV",
                        data=csv,
                        file_name=f"health_data_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                        mime="text/csv"
                    )
                else:
                    st.info("No data available to export.")
            except Exception as e:
                show_error_message(f"Error exporting data: {str(e)}")
        
    except Exception as e:
        show_error_message(f"Error generating reports: {str(e)}")

# Main app logic
def main():
    # Display the selected page
    if page == "Dashboard":
        dashboard_page()
    elif page == "Physical Activity":
        activity_page()
    elif page == "Nutrition":
        nutrition_page()
    elif page == "Hydration":
        hydration_page()
    elif page == "Sleep":
        sleep_page()
    elif page == "Health Metrics":
        health_metrics_page()
    elif page == "Reminders":
        reminders_page()
    elif page == "Reports & Analytics":
        reports_page()

    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #666; padding: 1rem;'>
            <p>🏥 Personal Health Tracker - Stay healthy, stay happy! 💪</p>
            <p><small>Track your activities, nutrition, hydration, sleep, and health metrics all in one place.</small></p>
        </div>
        """, 
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()