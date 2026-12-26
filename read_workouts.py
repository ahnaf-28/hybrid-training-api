import sqlite3

connection = sqlite3.connect("gym.db")
cursor = connection.cursor()

def all_workouts():
    
    cursor.execute("SELECT * FROM workouts ORDER BY date DESC")
    rows = cursor.fetchall()
    return rows

for row in all_workouts():
    print(row)
connection.close()