from db import connect_db

def login():
    while True:
        print("\n===== HOSPITAL SYSTEM =====")
        print("1. Login")
        print("2. Sign Up")

        choice = input("Enter choice: ")

        if choice == "1":
            username = input("Username: ")
            password = input("Password: ")

            conn = connect_db()
            cursor = conn.cursor()

            query = "SELECT * FROM users WHERE username=%s AND password=%s"
            cursor.execute(query, (username, password))

            user = cursor.fetchone()

            if user:
                print("✅ Login Successful")
                from dashboard import open_dashboard
                open_dashboard()
                return
            else:
                print("❌ Invalid username or password")

        elif choice == "2":
            username = input("Enter new username: ")
            password = input("Enter new password: ")

            conn = connect_db()
            cursor = conn.cursor()

            query = "INSERT INTO users (username, password) VALUES (%s, %s)"

            try:
                cursor.execute(query, (username, password))
                conn.commit()
                print("✅ Signup Successful! You can now login.")
            except:
                print("❌ Error: Username may already exist")

        else:
            print("Invalid choice")

login()