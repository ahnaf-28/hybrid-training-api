import sqlite3

connection = sqlite3.connect("gym.db")
cursor = connection.cursor()

cursor.execute(
    "INSERT INTO workouts (date, notes, bodyweight) VALUES (?, ?, ?)",
    ("2026-12-19", "leg day", 80.5),
)

connection.commit()
connection.close()