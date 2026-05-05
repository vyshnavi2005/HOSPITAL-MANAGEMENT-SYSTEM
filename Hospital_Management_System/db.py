import mysql.connector

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="vyshnavi@05",  # 👈 change this
        database="hospital_db"
    )