import sqlite3

connection = sqlite3.connect("gym.db")
cursor = connection.cursor()

def all_exercises():
    cursor.execute("SELECT * FROM exercises ORDER BY name ")
    return cursor.fetchall()

for row in all_exercises():
    print(row)

connection.close()