# Pure Python Student Management System

## 1. What is this System?
This is a simple Web-based Student Management System used to perform CRUD (Create, Read, Update, Delete) operations on student records. It features an Admin Login and a Dashboard.

## 2. Why Pure Python?
This project demonstrates how web servers work "under the hood" without relying on heavy frameworks like Flask or Django. It uses Python's built-in `http.server` to manually handle HTTP requests, headers, and routing.

## 3. How it Works
- **Frontend**: HTML forms send data to the server via GET or POST requests.
- **Backend**: `server.py` listens on port 8000. It intercepts requests (e.g., `/login`, `/add_student`), processes the logic, connects to MySQL, and sends back HTML responses.
- **Database**: MySQL stores admin credentials and student details.

## 4. Prerequisites
1. **Python 3.x** installed.
2. **MySQL Server** (XAMPP, WAMP, or standalone MySQL) running.
3. **mysql-connector-python** library.

## 5. How to Run Step-by-Step

### Step 1: Install Library
Open your terminal/command prompt and install the MySQL connector:
```bash
pip install mysql-connector-python
```

### Step 2: Setup Database
1. Open your MySQL tool (phpMyAdmin or Workbench).
2. Create a new database or simply import the file:
   - Copy content from `database.sql`.
   - Run the SQL queries to create the database, tables, and dummy data.

### Step 3: Configure Server
Open `server.py` and check the `DB_CONFIG` dictionary at the top. Ensure the password matches your MySQL setup (default for XAMPP is empty string `""`).

### Step 4: Run Server
In the terminal, navigate to the project folder and run:
```bash
python server.py
```
You should see: `Starting server on port 8000...`

### Step 5: Use Application
1. Open browser: [http://localhost:8000](http://localhost:8000)
2. Login with:
   - **Username**: `admin`
   - **Password**: `password123`
