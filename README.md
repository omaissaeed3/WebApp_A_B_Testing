# AB Test Web App (Flask)
# Overview

This is simple web application demonstrating A/B Testing with:
- A static intro page 
- A login page that assigns users to Version A or Version B. 
- Session Stickiness so users always see the same version. 
- Button Click tracking with logs stored in data/clicks.csv

# Tech Stack
- Python 3.10+
- Flask 3.x
- HTML, Javascript (for tracking clicks)

# Set up and run 
```bash
python -m venv .venv

# Activate Virtual Environment
# Windows:

.\.venv\Scripts\activate

# macOS/Linux

#source .venv/bin/activate

pip install -r requirements.txt

python application.py

# Routes
/ - Intro Page
/login - Username input; assigns user to version A or Version B. 
/home - Displays Version A or B (Sticky per session)
/track - POST end point to record button clicks(JSON Payload)

# Metrics

data/clicks.csv

#Columns

timestamp, username, variant, button_id, ip

# Test Plan 

1. Visit /login and enter username 
2. You will be assigned to Version A or Version B
3. Refresh /home and the version remains same.(Stickiness)
4. Click the buttons on the page. 
5. Open the clicks.csv file and check the data is logged. 



