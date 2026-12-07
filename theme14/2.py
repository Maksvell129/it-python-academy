import sqlite3

print(sqlite3.sqlite_version)


connection = sqlite3.connect("database.db")
cursor = connection.cursor()
cursor.execute(
    "SELECT * FROM users WHERE id = 3",
)

user = cursor.fetchone()
connection.close()

print(type(user))