import sqlite3
connection = sqlite3.connect("gym.db")
cursor = connection.cursor()

def delete_workout(workout_id):
    cursor.execute(
        "DELETE FROM workouts WHERE id = ?",
        (workout_id,),
    )
    connection.commit()

delete_workout(6)
delete_workout(7)
connection.close()