# ⏱️ ChronoTrack — Personal Time Management System

**ChronoTrack** is a personal productivity and time-management application developed using Python, Flask, HTML, CSS, and JavaScript. It helps users organise daily tasks, manage schedules, track time, build habits, and analyse their productivity through visual reports.

The application uses local CSV files for data storage and provides a simple, interactive dashboard for managing everyday activities.

---

## ✨ Features

### 1. Dashboard
- Overview of total, completed, and pending tasks.
- Summary of tracked time.
- Quick navigation to application modules.

### 2. Task Management
- Create and manage daily tasks.
- Assign categories and priority levels.
- Set due dates and estimated completion times.
- Mark tasks as completed or reopen them.
- Delete tasks when no longer required.

### 3. Schedule Management
- Create and organise daily schedules.
- Set event dates and time durations.
- Prevent overlapping scheduled events.
- Add notes to individual events.

### 4. Time Tracker
- Start and stop work sessions.
- Categorise activities.
- Record session duration.
- Maintain a history of tracked activities.

### 5. Habit Tracker
- Create personal habits.
- Set weekly targets.
- Record daily habit completion.
- Monitor consistency.

### 6. Productivity Analytics
- View task completion statistics.
- Analyse tracked time.
- Generate visual reports using Matplotlib.
- View task completion and activity breakdown charts.

### 7. Desktop Companion
- Simple Tkinter-based desktop timer.
- Start and stop focus sessions.
- View completed session duration.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Flask | Backend and API development |
| HTML5 | Webpage structure |
| CSS3 | Styling and responsive layout |
| JavaScript | Frontend interactions |
| CSV | Local data storage |
| NumPy | Numerical operations |
| Pandas | Data analysis |
| Matplotlib | Data visualisation |
| Seaborn | Visualisation library |
| Tkinter | Desktop companion |
| Git & GitHub | Version control |

---

## 📁 Project Structure

```text
ChronoTrack/
│
├── backend/
│   ├── __init__.py
│   ├── app.py
│   ├── routes.py
│   ├── task_manager.py
│   ├── schedule_manager.py
│   ├── time_tracker.py
│   ├── habit_manager.py
│   ├── analytics.py
│   └── file_handler.py
│
├── frontend/
│   ├── index.html
│   ├── dashboard.html
│   ├── tasks.html
│   ├── schedule.html
│   ├── tracker.html
│   ├── habits.html
│   ├── analytics.html
│   │
│   ├── css/
│   │   └── style.css
│   │
│   └── js/
│       ├── common.js
│       ├── dashboard.js
│       ├── tasks.js
│       ├── schedule.js
│       ├── tracker.js
│       ├── habits.js
│       └── analytics.js
│
├── data/
│   ├── tasks.csv
│   ├── schedule.csv
│   ├── activities.csv
│   └── habits.csv
│
├── desktop/
│   └── time_manager.py
│
├── tests/
│   └── test_managers.py
│
├── visualizations/
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or above
- Visual Studio Code (recommended)
- Git (optional)

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/ChronoTrack.git
```

### Step 2: Navigate to the project directory

```bash
cd ChronoTrack
```

### Step 3: Create a virtual environment

**Windows:**

```powershell
python -m venv venv
```

### Step 4: Activate the virtual environment

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Run the application

```bash
python -m backend.app
```

### Step 7: Open in your browser

```text
http://127.0.0.1:5000
```

---

## 🖥️ Running the Desktop Companion

To launch the Tkinter desktop application:

```bash
python -m desktop.time_manager
```

---

## 📊 Generating Analytics

1. Start the ChronoTrack web application.
2. Open the Analytics section.
3. Click **Generate Charts**.
4. View the generated productivity reports.

Charts are saved inside the `visualizations/` directory.

---

## 🧪 Running Tests

Run the following command from the project root:

```bash
python -m unittest discover -s tests -v
```

---

## 💾 Data Storage

ChronoTrack stores application records locally using CSV files.

- `tasks.csv` — Task information
- `schedule.csv` — Scheduled events
- `activities.csv` — Tracked sessions
- `habits.csv` — Habit records

No external database or paid API is required.

---

## 🎯 Project Objectives

- Practise Python programming and modular development.
- Understand frontend and backend integration.
- Work with CSV files for data persistence.
- Apply data handling concepts using Pandas and NumPy.
- Generate charts and visual reports.
- Understand API development using Flask.
- Build a practical productivity application.

---

## 🔮 Future Improvements

- User authentication and individual profiles.
- Calendar integration.
- Weekly and monthly productivity reports.
- Exportable productivity summaries.
- Improved desktop timer integration.
- Database support using SQLite.

---

## 👨‍💻 Developer

**Madhav Vats**

B.Tech CSE — Data Science Student  
K.R. Mangalam University

**Areas of Interest:** Python Development | Data Science | Web Development | Linux

---

## 📄 License

This project is intended for educational and personal learning purposes.

---

**ChronoTrack — Plan Better. Focus Smarter. Manage Your Time.**