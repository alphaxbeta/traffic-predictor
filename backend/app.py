from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import joblib
from pydantic import BaseModel
import sqlite3
import os

# Initialize FastAPI
app = FastAPI()

# Enable CORS so frontend can call the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load trained ML model
model_path = os.path.join(os.path.dirname(__file__), "model.pkl")
model = joblib.load(model_path)

# Connect to SQLite database
conn = sqlite3.connect("traffic.db", check_same_thread=False)
cursor = conn.cursor()

# Create predictions table if it doesn't exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS predictions(
id INTEGER PRIMARY KEY AUTOINCREMENT,
hour INTEGER,
day INTEGER,
temperature REAL,
clouds INTEGER,
rain REAL,
prediction INTEGER
)
""")

conn.commit()

# Input schema
class TrafficInput(BaseModel):
    hour: int
    day: int
    temp: float
    clouds: int
    rain: float


# Prediction API
@app.post("/predict")
def predict(data: TrafficInput):

    features = [[data.hour, data.day, data.temp, data.clouds, data.rain]]

    prediction = model.predict(features)[0]

    cursor.execute("""
    INSERT INTO predictions(hour, day, temperature, clouds, rain, prediction)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (data.hour, data.day, data.temp, data.clouds, data.rain, prediction))

    conn.commit()

    return {"traffic_level": int(prediction)}


# Prediction history API
@app.get("/history")
def history():
    cursor.execute("SELECT * FROM predictions")
    rows = cursor.fetchall()
    return rows