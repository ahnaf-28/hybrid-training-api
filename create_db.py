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
cursor.execute("""
    CREATE TABLE IF NOT EXISTS exercises(
                    id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL,
                    primary_muscle TEXT,
                    uses_bodyweight INTEGER)
""")
print("table created")