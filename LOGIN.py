import sqlite3
import hashlib
import re

# -----------------------------
# Database Setup (One-time use)
# -----------------------------
def setup_database():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        )
    """)

    # Insert sample user (username: admin, password: admin123)
    password_hash = hashlib.sha256("admin123".encode()).hexdigest()

    try:
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            ("admin", password_hash)
        )
    except sqlite3.IntegrityError:
        pass  # user already exists

    conn.commit()
    conn.close()


# -----------------------------
# Input Validation
# -----------------------------
def validate_input(username, password):
    if not username or not password:
        return False

    # Only allow letters and numbers
    if not re.match("^[A-Za-z0-9]+$", username):
        return False

    return True


# -----------------------------
# Secure Login Function
# -----------------------------
def secure_login(username, password):
    if not validate_input(username, password):
        return "Invalid input format"

    hashed_password = hashlib.sha256(password.encode()).hexdigest()

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # Parameterized query (Prevents SQL Injection)
    cursor.execute(
        "SELECT * FROM users WHERE username = ? AND password = ?",
        (username, hashed_password)
    )

    user = cursor.fetchone()
    conn.close()

    if user:
        return "Login Successful"
    else:
        return "Invalid Username or Password"


# -----------------------------
# Main Program
# -----------------------------
if __name__ == "__main__":
    setup_database()

    print("=== Secure Login System ===")
    uname = input("Enter Username: ")
    pwd = input("Enter Password: ")

    result = secure_login(uname, pwd)
    print(result)