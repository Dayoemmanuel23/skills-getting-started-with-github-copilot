"""
High School Management System API

A super simple FastAPI application that allows students to view and sign up
for extracurricular activities at Mergington High School.
"""

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
import os
from pathlib import Path

app = FastAPI(title="Mergington High School API",
              description="API for viewing and signing up for extracurricular activities")

# Mount the static files directory
current_dir = Path(__file__).parent
app.mount("/static", StaticFiles(directory=os.path.join(Path(__file__).parent,
          "static")), name="static")

# In-memory activity database
activities = {
    "Chess Club": {
        "description": "Learn strategies and compete in chess tournaments",
        "schedule": "Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 12,
        "participants": ["michael@mergington.edu", "daniel@mergington.edu"]
    },
    "Programming Class": {
        "description": "Learn programming fundamentals and build software projects",
        "schedule": "Tuesdays and Thursdays, 3:30 PM - 4:30 PM",
        "max_participants": 20,
        "participants": ["emma@mergington.edu", "sophia@mergington.edu"]
    },
    "Gym Class": {
        "description": "Physical education and sports activities",
        "schedule": "Mondays, Wednesdays, Fridays, 2:00 PM - 3:00 PM",
        "max_participants": 30,
        "participants": ["john@mergington.edu", "olivia@mergington.edu"]
    }
}


@app.get("/")
def root():
    return RedirectResponse(url="/static/index.html")


@app.get("/activities")
def get_activities():
    return activities


@app.post("/activities/{activity_name}/signup")
def signup_for_activity(activity_name: str, email: str):
    """Sign up a student for an activity"""
    # Validate activity exists
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="Activity not found")

    # Get the specific activity
    activity = activities[activity_name]

    # Add student
    activity["participants"].append(email)
    return {"message": f"Signed up {email} for {activity_name}"}


@app.get("/blood-pressure/check")
def check_blood_pressure(systolic: int, diastolic: int):
    """Check blood pressure and return category and recommendation"""
    if systolic <= 0 or diastolic <= 0:
        raise HTTPException(status_code=400, detail="Blood pressure values must be positive numbers")

    if systolic > 180 or diastolic > 120:
        category = "Hypertensive Crisis"
        recommendation = "Seek emergency medical care immediately."
        color = "danger"
    elif systolic >= 140 or diastolic >= 90:
        category = "High Blood Pressure Stage 2"
        recommendation = "Consult a doctor as soon as possible. Lifestyle changes and medication may be needed."
        color = "high"
    elif systolic >= 130 or diastolic >= 80:
        category = "High Blood Pressure Stage 1"
        recommendation = "Talk to your doctor about lifestyle changes and possible medication."
        color = "elevated"
    elif systolic >= 120 and diastolic < 80:
        category = "Elevated"
        recommendation = "Adopt healthy lifestyle changes to prevent high blood pressure."
        color = "warning"
    else:
        category = "Normal"
        recommendation = "Great! Maintain a healthy lifestyle to keep your blood pressure in check."
        color = "normal"

    return {
        "systolic": systolic,
        "diastolic": diastolic,
        "category": category,
        "recommendation": recommendation,
        "color": color
    }
