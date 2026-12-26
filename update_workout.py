import sqlite3

connection = sqlite3.connect("gym.db")
cursor = connection.cursor()
def update_bodyweight(workout_id, new_bodyweight):
        cursor.execute(
            "UPDATE workouts SET bodyweight = ? WHERE id = ?",
            (new_bodyweight, workout_id),
        )
        connection.commit()
        
update_bodyweight(2, 81.0)
connection.close()