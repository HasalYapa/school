import mysql.connector

class DBActions:
    def __init__(self, db_config):
        self.db_config = db_config

    def get_db_connection(self):
        try:
            return mysql.connector.connect(**self.db_config)
        except mysql.connector.Error as err:
            print(f"Error connecting to DB: {err}")
            return None

    def check_login(self, username, password):
        conn = self.get_db_connection()
        if not conn: return False
        try:
            cursor = conn.cursor()
            query = "SELECT * FROM admin WHERE username=%s AND password=%s"
            cursor.execute(query, (username, password))
            user = cursor.fetchone()
            return user is not None
        except mysql.connector.Error as err:
            print(f"Login error: {err}")
            return False
        finally:
            if conn and conn.is_connected():
                conn.close()

    def add_student(self, data):
        conn = self.get_db_connection()
        if not conn:
            return
        try:
            cursor = conn.cursor()
            query = "INSERT INTO students (student_id, name, age, course, email) VALUES (%s, %s, %s, %s, %s)"
            cursor.execute(query, (data['student_id'], data['name'], data['age'], data['course'], data['email']))
            conn.commit()
        except mysql.connector.Error as err:
            print(f"Add Student error: {err}")
        finally:
            if conn and conn.is_connected():
                conn.close()

    def get_all_students(self):
        conn = self.get_db_connection()
        if not conn:
            return []
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM students")
            students = cursor.fetchall()
            return students
        except mysql.connector.Error as err:
            print(f"Get Students error: {err}")
            return []
        finally:
            if conn and conn.is_connected():
                conn.close()

    def get_student_by_id(self, id):
        conn = self.get_db_connection()
        if not conn:
            return None
        try:
            cursor = conn.cursor(dictionary=True)
            query = "SELECT * FROM students WHERE id = %s"
            cursor.execute(query, (id,))
            student = cursor.fetchone()
            return student
        except mysql.connector.Error as err:
            print(f"Get Student by ID error: {err}")
            return None
        finally:
            if conn and conn.is_connected():
                conn.close()

    def update_student(self, id, data):
        conn = self.get_db_connection()
        if not conn:
            return
        try:
            cursor = conn.cursor()
            query = "UPDATE students SET student_id = %s, name = %s, age = %s, course = %s, email = %s WHERE id = %s"
            cursor.execute(query, (data['student_id'], data['name'], data['age'], data['course'], data['email'], id))
            conn.commit()
        except mysql.connector.Error as err:
            print(f"Update Student error: {err}")
        finally:
            if conn and conn.is_connected():
                conn.close()

    def delete_student(self, id):
        conn = self.get_db_connection()
        if not conn:
            return
        try:
            cursor = conn.cursor()
            query = "DELETE FROM students WHERE id = %s"
            cursor.execute(query, (id,))
            conn.commit()
        except mysql.connector.Error as err:
            print(f"Delete Student error: {err}")
        finally:
            if conn and conn.is_connected():
                conn.close()

# Database Configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'newpassword123',
    'database': 'student_management_system'
}

db_actions = DBActions(DB_CONFIG)
