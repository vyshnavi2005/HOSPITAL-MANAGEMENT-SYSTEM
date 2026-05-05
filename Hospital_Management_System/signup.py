from db import connect_db

def signup():
    username = input("Enter username: ")
    password = input("Enter password: ")
    role = input("Enter role (admin/doctor/patient): ")

    conn = connect_db()
    cursor = conn.cursor()

    query = "INSERT INTO users (username, password, role) VALUES (%s, %s, %s)"
    cursor.execute(query, (username, password, role))

    conn.commit()

    print("✅ Signup Successful")