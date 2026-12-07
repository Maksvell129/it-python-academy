import psycopg2

connection = psycopg2.connect(
    host="localhost",
    database="shop",
    user="postgres",
    password="password"
)

cursor = connection.cursor()

cursor.execute(
    "SELECT id, name FROM users"
)

users = cursor.fetchall()
