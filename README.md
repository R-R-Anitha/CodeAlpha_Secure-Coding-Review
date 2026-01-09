# 🔐 Secure Login System (Python + SQLite)

This project demonstrates a **secure login system** built using **Python**, **SQLite**, and **SHA-256 password hashing**.
It follows basic security best practices such as **input validation**, **password hashing**, and **SQL injection prevention**.

---

## 📌 Features

* User authentication using username and password
* Passwords stored securely using **SHA-256 hashing**
* Uses **SQLite** database (no external setup needed)
* Prevents **SQL Injection** using parameterized queries
* Validates user input to allow only safe characters
* Beginner-friendly and easy to understand

---

## 🛠 Technologies Used

* **Python 3**
* **SQLite3** (built-in database)
* **hashlib** (for password hashing)
* **re (Regular Expressions)** for input validation

---

## 📂 Project Structure

```
secure-login-system/
│
├── users.db          # SQLite database (auto-created)
├── login.py          # Main Python program
└── README.md         # Project documentation
```

---

## ⚙️ How the Program Works

### 1️⃣ Database Setup

* Creates a SQLite database (`users.db`)
* Creates a `users` table if it does not already exist
* Inserts a sample user:

  * **Username:** `admin`
  * **Password:** `admin123` (stored as a hashed value)

---

### 2️⃣ Input Validation

* Ensures username and password are not empty
* Allows **only letters and numbers** in the username
* Prevents invalid or malicious input

---

### 3️⃣ Secure Login Process

* Converts the entered password into a SHA-256 hash
* Compares hashed input with stored hashed password
* Uses **parameterized SQL queries** to avoid SQL Injection

---

## ▶️ How to Run the Project

1. Make sure Python is installed:

   ```bash
   python --version
   ```

2. Run the program:

   ```bash
   python login.py
   ```

3. Enter login details when prompted:

## 🔒 Security Concepts Demonstrated

* Password hashing (SHA-256)
* SQL Injection prevention
* Secure credential storage
* Input sanitization and validation

---

## 🚀 Future Enhancements

* Add user registration feature
* Use stronger hashing (bcrypt / argon2)
* Implement account lock after multiple failed attempts
* Add GUI or web interface (Flask / Django)

---

## 👩‍💻 Author

**Anitha Ramaraj**
Learning Python, cybersecurity basics, and secure coding practices 🌱

---

## 📜 License

This project is for **educational purposes only**.
Feel free to use and modify it for learning or academic work.
