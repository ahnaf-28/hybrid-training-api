import sqlite3
connection = sqlite3.connect("gym.db")
cursor = connection.cursor()
cursor.execute("SELECT * FROM workouts")
rows = cursor.fetchall()

for row in rows:
    print(row)