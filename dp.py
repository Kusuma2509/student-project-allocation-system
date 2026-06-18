import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_sql_password",
    database="project_allocation"
)

print("Database Connected Successfully")