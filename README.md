# ChronoTrack

A practical, non-AI personal time-management application built with Python, Flask, HTML, CSS, JavaScript and CSV files.

## Features
- Dashboard with task and time summaries
- Task manager: categories, priorities, due dates, estimates, completion and deletion
- Schedule planner with overlapping-event validation
- Focus timer and saved session history
- Habit tracker with daily check-ins
- Analytics summary and generated Matplotlib charts
- Small Tkinter desktop timer companion
- Unit tests for core validation

## Requirements
Python 3.10 or newer.

## Windows setup (PowerShell)
```powershell
cd path\to\ChronoTrack
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m backend.app
```
Open http://127.0.0.1:5000 in your browser.

## Linux setup
```bash
cd ChronoTrack
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m backend.app
```

## Desktop companion
```bash
python -m desktop.time_manager
```
Tkinter must be installed with your Python distribution.

## Tests
```bash
python -m unittest discover -s tests -v
```

## Generate charts
Open Analytics in the web app and click **Generate charts**. Images are saved in `visualizations/`.

## Data storage
All records are stored locally in `data/*.csv`. Back up this folder to preserve your information.

## Notes
- The running web timer is held in server memory until stopped. Stop an active session before closing the server.
- This is a local development application. Do not expose Flask's debug server to the public internet.
- No AI, machine-learning, cloud account or paid API is used.
