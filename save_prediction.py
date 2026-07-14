import sqlite3
from datetime import datetime

conn = sqlite3.connect("diabetes.db")

cursor = conn.cursor()

cursor.execute("""
INSERT INTO predictions
(date, prediction, risk_score, risk_level)
VALUES (?, ?, ?, ?)
""",
(
    datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "Diabetic",
    82.0,
    "Very High Risk"
))

conn.commit()
conn.close()

print("Prediction Saved Successfully!")