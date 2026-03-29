import mysql.connector

# Configuration
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'S@lut1ons', # <--- MAKE SURE THIS MATCHES YOUR app.py PASSWORD
    'database': 'care_connect'
}

try:
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()

    # 1. Create Guardian
    print("Creating Guardian account...")
    cursor.execute("INSERT INTO users (username, password, role) VALUES ('guardian1', 'pass123', 'guardian')")
    guardian_id = cursor.lastrowid

    # 2. Create Old Person (linked to Guardian)
    print("Creating Grandpa account...")
    cursor.execute("INSERT INTO users (username, password, role, linked_user_id) VALUES ('grandpa1', 'pass123', 'old_person', %s)", (guardian_id,))

    conn.commit()
    print("\nSUCCESS! Users created.")
    print("Login 1: guardian1 / pass123")
    print("Login 2: grandpa1 / pass123")

except mysql.connector.Error as err:
    print(f"Error: {err}")
finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
