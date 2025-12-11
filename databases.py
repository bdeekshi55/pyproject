import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",          # change if needed
        password="123456",          # your MySQL password
        database="ems_db"     # database name created earlier
    )
