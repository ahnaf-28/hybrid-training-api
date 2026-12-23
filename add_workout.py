import sqlite3

connection = sqlite3.connect("gym.db")
cursor = connection.cursor()

workouts = [
    ("2026-12-15","push day", 80.2),
    ("2026-12-17","pull day", 80.4),
    ("2026-12-20","leg day", 80.6),
]

cursor.executemany(
    "INSERT INTO workouts (date, notes, bodyweight) VALUES (?, ?, ?)",
    workouts,
)

connection.commit()
connection.close()