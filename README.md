
# GRD-01 Smart Meter Load Forecasting

**Topic ID:** GRD-01  
**Project Title:** Smart Meter Load Forecasting  
**Pillar:** Smart Grid and Power Telemetry

---

## 1. Project Overview

The Smart Meter Load Forecasting project analyzes electricity consumption patterns using smart meter data. It processes historical energy readings and presents useful information through a Flask web application.

The system provides statistical analysis, data visualization, and animated consumption graphs to help understand electricity demand patterns.

## 2. Dataset Information

**Primary Dataset:** `block_0.csv`

**Additional Datasets:**
- `informations_households.csv`
- `hrly_irish_weather.csv`

**Dataset Source URL:** (https://www.kaggle.com/datasets/jeanmidev/smart-meters-in-london?select=informations_households.csv)

**Dataset License:** (CC BY 4.0)

### Dataset Variables

| Variable | Description |
|---|---|
| LCLid | Unique smart meter identifier |
| tstp | Date and time of the reading |
| energy(kWh/hh) | Energy consumption reading |

### Data Filtering and Cleaning

The project performs the following operations:

- Loads the smart meter dataset.
- Converts timestamps into datetime format.
- Converts energy readings into numeric values.
- Removes missing and duplicate records.
- Sorts readings by timestamp.
- Groups consumption by date and meter ID.

The current application uses `block_0.csv` as its primary analysis dataset.

### Dataset Acquisition

Download the dataset from its original source and place the required CSV files inside the `data/` folder.

If redistribution is not permitted by the dataset license, do not upload the original dataset to GitHub. Instead, provide permitted sample data and instructions for obtaining the full dataset.

## 3. Features

### Features Retained from Activity 10
- Flask web application.
- HTML templates using Jinja2.
- Python application routes.
- Basic web interface.

### New Features
- User registration and login.
- Password hashing.
- Protected dashboard.
- SQLite database.
- Dataset overview.
- Energy consumption statistics.
- Daily consumption graph.
- Energy distribution graph.
- Meter comparison graph.
- Daily consumption animation.
- Meter consumption animation.

## 4. Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Login
- Flask-WTF
- SQLite
- Pandas
- NumPy
- Matplotlib
- Pillow
- HTML
- CSS
- Jinja2


## 5. Project Structure

```text
GRD01_Smart_Meter/
│
├── analysis/
│   ├── __pycache__/
│   ├── __init__.py
│   ├── data_analysis.py
│   └── visualizations.py
│
├── data/
│   ├── block_0.csv
│   ├── informations_households.csv
│   └── hrly_irish_weather.csv
│   
├── outputs/
│   └── tables/
│       ├── cleaned_daily.csv
│       ├── cleaned_halfhourly.csv.gz
│       ├── cleaned_summary.csv
│       ├── correlation.csv
│       ├── descriptive_statistics.csv
│       ├── group_comparison_weekday_weekend.csv
│       ├── pipeline_timing.json
│       └── season_comparison_winter_summer.csv
│
├── static/
│   ├── animations/
│   ├── images/
│   └── static/
│
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   ├── index.html
│   ├── login.html
│   ├── logout.html
│   └── register.html
│
├── instance/
│   └── smart_meter.db
│
├── app.py
├── forms.py
├── models.py
├── GRD01_Smart_Meter_Analysis.ipynb
├── requirements.txt
├── README.md
└── .gitignore
```

**Note:** The `venv/`, `__pycache__/`, and database files are local/generated files and should generally not be committed to GitHub.

## 6. Installation and Environment Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Open the project folder in VS Code.

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

For Windows Command Prompt:

```cmd
venv\Scripts\activate.bat
```

### Step 4: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## 7. Secret Key Configuration

The application requires a Flask secret key for session management and CSRF protection.

For Windows PowerShell, configure a development secret key:

```powershell
$env:SECRET_KEY = "replace-with-a-long-random-secret"
```

Do not upload your actual secret key to GitHub.

## 8. Database Initialization

The application uses SQLite through Flask-SQLAlchemy.

The database tables are automatically created when the application starts using:

```python
with app.app_context():
    db.create_all()
```

A new database will be created if one does not already exist.

## 9. Running the Application

Make sure your virtual environment is activated and your dataset is in the correct folder.

Run:

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## 10. User Registration and Login

1. Open the application.
2. Click the Register option.
3. Enter your username, email, and password.
4. Submit the registration form.
5. Go to the Login page.
6. Enter your registered email and password.
7. Access the protected dashboard.

Click the Logout button to end your session.

## 11. Analysis Regeneration

The application processes the dataset when the dashboard is opened.

The analysis includes:

1. Dataset loading.
2. Data cleaning.
3. Dataset overview.
4. Energy consumption statistics.
5. Static graph generation.
6. Animated graph generation.

Generated visualizations are saved in the configured static folders.

## 12. Visualization Playback

The dashboard contains three static graphs:

- Daily Consumption
- Energy Distribution
- Meter Comparison

It also contains two animated visualizations:

- Daily Consumption Animation
- Meter Consumption Animation

Open the dashboard to view the generated graphs and animations.

## 13. Known Limitations

- The current analysis primarily uses `block_0.csv`.
- Results depend on the quality and availability of the dataset.
- Missing or invalid readings may be removed during data cleaning.
- The application requires the dataset to be available locally.
- Forecasting is not included unless implemented separately.
- Historical consumption patterns do not guarantee future electricity demand.
- The application is designed for academic and local research use.

## 14. Project Purpose

This project demonstrates how smart meter data can be processed and analyzed to understand electricity consumption patterns. Through statistical analysis, graphs, animations, and a Flask dashboard, users can explore historical energy demand and compare smart meter consumption.

---

**Project:** GRD-01 Smart Meter Load Forecasting  
**Course:** Computer Programming 1
