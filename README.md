# Personal_Health_Tracker🏥

A comprehensive health tracking application with both CLI and web interfaces, built with Python and Streamlit.

## Features

### 📊 Dashboard
- Overview of all health metrics
- Visual charts and analytics
- Quick access to recent activities

### 🏃‍♂️ Physical Activity Tracking
- Log various activities with duration and calories burned
- View activity history
- Analytics on calorie burn by activity type
- Activity management (add, update, delete)

### 🍎 Nutrition Management
- Track meals and calorie intake
- View nutrition history
- Daily calorie intake trends
- Meal management

### 💧 Hydration Monitoring
- Log daily water intake
- Track hydration patterns
- Daily intake goals and recommendations
- Visual progress tracking

### 😴 Sleep Tracking
- Record sleep start and end times
- Calculate sleep duration automatically
- Sleep pattern analysis
- Sleep quality trends

### 📊 Health Metrics
- Track weight and BMI over time
- Visual health trends
- BMI category indicators
- Progress tracking

### ⏰ Reminder System
- Set reminders for various health activities
- Mark reminders as complete
- Categorized reminders
- Reminder management

### 📈 Reports & Analytics
- Comprehensive health reports
- Data export functionality
- Health insights and trends
- Caloric balance calculations

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)
- Internet connection for Supabase database

### Quick Setup
1. **Clone or download this repository**
   ```bash
   git clone https://github.com/sharvani1357/personal_health_tracker.git
   cd personal_health_tracker
   ```

2. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure database** (see Configuration section below)

## Usage

### 🖥️ Web Interface (Recommended)

#### Option 1: Using the Batch File (Windows)
1. **Double-click** `run_app.bat` 
2. The application will automatically:
   - Check for Python installation
   - Install missing packages if needed
   - Start the Streamlit server
   - Open your default browser

#### Option 2: Command Line
1. **Run the Streamlit app:**
   ```bash
   streamlit run app.py
   ```

2. **Open your browser** to the provided URL (usually http://localhost:8501)

#### Option 3: Manual Python Execution
```bash
python -m streamlit run app.py
```

### 🖥️ Command Line Interface (Legacy)
For advanced users who prefer terminal interaction:
```bash
python src/cli/main.py
```

### 🌐 Access Options
- **Local access**: http://localhost:8501
- **Network access**: Use the Network URL shown in terminal to access from other devices
- **Mobile friendly**: The web interface is responsive and works on mobile devices

## ⚙️ Configuration

### Database Setup (Supabase)

1. **Create Supabase Account**
   - Go to [supabase.com](https://supabase.com) and create a free account
   - Create a new project

2. **Get Credentials**
   - Go to Settings → API
   - Copy your Project URL and Public API Key (anon key)

3. **Update Configuration**
   Edit `src/config.py` with your credentials:
   ```python
   SUPABASE_URL = "https://your-project-ref.supabase.co"
   SUPABASE_KEY = "your-public-api-key-here"
   ```

4. **Database Tables**
   The application will automatically work with these tables:
   - `activities` - Physical activity records
   - `nutrition` - Meal and calorie tracking  
   - `hydration` - Water intake records
   - `sleep` - Sleep tracking data
   - `health_metrics` - Weight and BMI records
   - `reminders` - Reminder system

   > **Note**: Tables will be created automatically when you first add data through the app.

## Database Schema

The application expects the following tables in your Supabase database:
- `activities` - Physical activity records
- `nutrition` - Meal and calorie tracking
- `hydration` - Water intake records
- `sleep` - Sleep tracking data
- `health_metrics` - Weight and BMI records
- `reminders` - Reminder system

## Features Overview

### Interactive Dashboard
- Real-time health metrics
- Visual charts using Plotly
- Quick overview cards
- Recent activity summaries

### Data Management
- Full CRUD operations for all data types
- Data validation and error handling
- Export functionality for data backup
- User-friendly forms and interfaces

### Analytics & Insights
- Trend analysis across all health metrics
- Caloric balance calculations
- Progress tracking over time
- Visual representations of data

### User Experience
- Responsive design
- Intuitive navigation
- Success/error message system
- Expandable sections for better organization

## Technology Stack

- **Frontend**: Streamlit
- **Backend**: Python services and DAOs
- **Database**: Supabase (PostgreSQL)
- **Visualization**: Plotly
- **Data Processing**: Pandas

## File Structure

```
personal_health_tracker/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── run_app.bat           # Windows startup script
├── README.md             # Documentation
└── src/
    ├── config.py         # Database configuration
    ├── cli/
    │   └── main.py       # CLI interface
    ├── dao/              # Data Access Objects
    │   ├── activity_dao.py
    │   ├── nutrition_dao.py
    │   ├── hydration_dao.py
    │   ├── sleep_dao.py
    │   ├── health_metrics_dao.py
    │   └── reminder_dao.py
    └── services/         # Business logic layer
        ├── activity_service.py
        ├── nutrition_service.py
        ├── hydration_service.py
        ├── sleep_service.py
        ├── health_metrics_service.py
        ├── reminder_service.py
        └── report_service.py
```

## 🚀 Getting Started

### Step-by-Step Setup

1. **📥 Download/Clone the Repository**
   ```bash
   git clone https://github.com/sharvani1357/personal_health_tracker.git
   ```

2. **🗄️ Setup Database**
   - Create a free account at [Supabase](https://supabase.com)
   - Create a new project
   - Copy your project URL and API key
   - Update `src/config.py` with your credentials

3. **📦 Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **🏃‍♂️ Run the Application**
   - **Windows**: Double-click `run_app.bat`
   - **Command Line**: `streamlit run app.py`
   - **Python**: `python -m streamlit run app.py`

5. **🎯 Start Tracking**
   - Navigate to http://localhost:8501
   - Begin logging your health data!

## 💡 Tips for Best Experience

### 📊 Data Management
- **Consistent Logging**: Enter data daily for accurate trends
- **Use Categories**: Organize activities and meals by type
- **Set Realistic Goals**: Use BMI and hydration targets as guides
- **Regular Backups**: Export your data periodically

### 🎨 Interface Tips
- **Navigation**: Use the sidebar to switch between sections
- **Charts**: Hover over charts for detailed information
- **Forms**: Use expandable sections to keep interface clean
- **Mobile**: Access from your phone using the network URL

### 🔧 Troubleshooting
- **App won't start**: Ensure Python 3.7+ is installed
- **Database errors**: Check your Supabase credentials in `src/config.py`
- **Charts not loading**: Refresh the page or check internet connection
- **Slow performance**: Clear browser cache or restart the app

## 📈 Advanced Usage

### Data Export & Analysis
- Export all data to CSV from the Reports section
- Import data into Excel or Google Sheets for advanced analysis
- Set up automated backups using the export feature

### Customization
- Modify chart colors and themes in `app.py`
- Add custom health metrics in the services layer
- Create additional reminder categories
- Customize BMI and hydration targets

## 🤝 Contributing

We welcome contributions! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Support

If you encounter issues:
1. Check the troubleshooting section above
2. Review the GitHub issues page
3. Create a new issue with detailed information
4. Include error messages and system information

## 🎯 Future Enhancements

Planned features:
- 📱 Mobile app version
- 🔔 Push notifications for reminders
- 📊 Advanced analytics and ML insights
- 👥 Multi-user support
- 🏥 Healthcare provider integration
- 📱 Wearable device sync

---

## ⭐ Star This Project

If you find this health tracker useful, please give it a star on GitHub! ⭐

**Stay healthy, stay happy!** �💪🎯

---

*Built with ❤️ using Python, Streamlit, and Supabase*
