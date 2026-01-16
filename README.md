==============================
PARENTAL MONITOR PROJECT
SETUP, RUN & ARCHITECTURE
==============================

---------- ARCHITECTURE ----------

[ Child / User ]
        |
        v
+-------------------+
|   Laptop (Linux)  |
+-------------------+
        |
        v
+-----------------------------+
| Python Backend (Tracking)   |
|-----------------------------|
| App Tracker (psutil)        |
| File Monitor (watchdog)     |
| Web Logger (optional)       |
+-----------------------------+
        |
        v
+-----------------------------+
| logs/activity.log           |
+-----------------------------+
        |
        v
+-----------------------------+
| Flask Dashboard (UI)        |
| http://127.0.0.1:5050       |
+-----------------------------+

---------------------------------
SETUP & RUN COMMANDS
---------------------------------

# 1. Go to project directory
cd ~/parental-monitor

# 2. Create virtual environment (only once)
python3 -m venv venv

# 3. Activate virtual environment
source venv/bin/activate

# 4. Install dependencies
pip install flask psutil watchdog sqlite-utils

# 5. Create logs directory (important)
mkdir -p logs
touch logs/activity.log

# 6. Run backend monitoring (Terminal 1)
python backend/main.py

# 7. Run dashboard (Terminal 2)
source venv/bin/activate
python dashboard/app.py

# 8. Open dashboard in browser
http://127.0.0.1:5050

---------------------------------
GIT & GITHUB COMMANDS
---------------------------------

# Initialize git
git init

# Create .gitignore
echo -e "venv/\nlogs/\n__pycache__/\n*.log\n*.pyc" > .gitignore

# Add files
git add .

# Commit
git commit -m "Initial commit: Parental monitoring application"

# Set branch to main
git branch -M main

# Add GitHub remote (replace USERNAME)
git remote add origin https://github.com/USERNAME/parental-monitor.git

# Push to GitHub
git push -u origin main

---------------------------------
WHAT THIS PROJECT DOES
---------------------------------

- Tracks applications opened on the laptop
- Tracks file and directory activity
- Logs backend activity in real time
- Displays activity in a Flask dashboard
- Uses ethical, transparent monitoring
- No keylogging, no screen capture
- Local data only (safe & private)

---------------------------------
END
---------------------------------
