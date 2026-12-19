import sqlite3

connection = sqlite3.connect("gym.db")
cursor = connection.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS workouts (
        id INTEGER PRIMARY KEY,
        date TEXT NOT NULL,
        notes TEXT,
        bodyweight REAL
    )
""")

print("table created")