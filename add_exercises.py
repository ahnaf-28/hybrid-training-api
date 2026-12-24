import sqlite3
connection = sqlite3.connect("gym.db")

cursor = connection.cursor()

exercises = [
    ("Squat", "legs", 0),
    ("Deadlift", "back", 0),
    ("Bench press", "chest", 0),
    ("Pull-up", "back", 1),
    ("Dip", "chest", 1),
    ("Push-up", "chest", 1),
]
cursor.executemany(
    "INSERT INTO exercises (name, primary_muscle, uses_bodyweight) VALUES(?,?,?)",
    exercises
)
connection.commit()
connection.close()