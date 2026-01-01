
import http.server
import socketserver
import urllib.parse
import os
from actions import db_actions

PORT = 8000

class MyHandler(http.server.SimpleHTTPRequestHandler):

    def do_GET(self):
        if self.path.startswith('/static/'):
            return super().do_GET()

        if self.path == '/' or self.path == '/login':
            self.serve_template('login.html')
        elif self.path == '/dashboard':
            self.serve_template('dashboard.html')
        elif self.path == '/add_student':
            self.serve_template('add_student.html')
        elif self.path.startswith('/edit_student'):
            query = urllib.parse.urlparse(self.path).query
            params = urllib.parse.parse_qs(query)
            student_id_pk = params.get('id', [''])[0]
            student = db_actions.get_student_by_id(student_id_pk)
            if student:
                self.serve_edit_template(student)
            else:
                self.send_error(404, "Student not found")
        elif self.path.startswith('/delete_student'):
            query = urllib.parse.urlparse(self.path).query
            params = urllib.parse.parse_qs(query)
            student_id_pk = params.get('id', [''])[0]
            db_actions.delete_student(student_id_pk)
            self.redirect('/view_students')
        elif self.path == '/view_students':
            self.serve_view_students()
        elif self.path == '/logout':
            self.send_response(303)
            self.send_header('Location', '/login')
            self.end_headers()
        else:
            self.send_error(404, "Page Not Found")

    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length).decode('utf-8')
        params = urllib.parse.parse_qs(post_data)

        if self.path == '/login':
            username = params.get('username', [''])[0]
            password = params.get('password', [''])[0]
            
            if db_actions.check_login(username, password):
                self.redirect('/dashboard')
            else:
                self.send_response(200)
                self.send_header('Content-type', 'text/html')
                self.end_headers()
                self.wfile.write(b"<h1>Login Failed! <a href='/login'>Try Again</a></h1>")
        
        elif self.path == '/add_student':
            student_data = {
                'student_id': params.get('student_id', [''])[0],
                'name': params.get('name', [''])[0],
                'age': params.get('age', [''])[0],
                'course': params.get('course', [''])[0],
                'email': params.get('email', [''])[0]
            }
            db_actions.add_student(student_data)
            self.redirect('/view_students')
        
        elif self.path == '/edit_student':
            id_pk = params.get('id', [''])[0]
            student_data = {
                'student_id': params.get('student_id', [''])[0],
                'name': params.get('name', [''])[0],
                'age': params.get('age', [''])[0],
                'course': params.get('course', [''])[0],
                'email': params.get('email', [''])[0]
            }
            db_actions.update_student(id_pk, student_data)
            self.redirect('/view_students')

    def serve_template(self, filename):
        try:
            with open(os.path.join('templates', filename), 'r', encoding='utf-8') as f:
                content = f.read()
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(content.encode('utf-8'))
        except FileNotFoundError:
            self.send_error(404, f"Template {filename} not found")

    def serve_view_students(self):
        students = db_actions.get_all_students()
        rows_html = ""

        for s in students:
            rows_html += f"""
            <tr>
                <td>{s['student_id']}</td>
                <td>{s['name']}</td>
                <td>{s['age']}</td>
                <td>{s['course']}</td>
                <td>{s['email']}</td>
                <td>
                    <a href='/edit_student?id={s['id']}'>Edit</a> | 
                    <a href='/delete_student?id={s['id']}' onclick="return confirm('Are you sure?')">Delete</a>
                </td>
            </tr>
            """
        
        try:
            with open(os.path.join('templates', 'view_students.html'), 'r', encoding='utf-8') as f:
                content = f.read()
            
            content = content.replace('<!-- STUDENT_ROWS -->', rows_html)
            
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(content.encode('utf-8'))
        except FileNotFoundError:
            self.send_error(404, "view_students.html not found")

    def serve_edit_template(self, student):
        try:
            with open(os.path.join('templates', 'edit_student.html'), 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Replace placeholders with student data
            content = content.replace('{{id}}', str(student['id']))
            content = content.replace('{{student_id}}', str(student['student_id']))
            content = content.replace('{{name}}', str(student['name']))
            content = content.replace('{{age}}', str(student['age']))
            content = content.replace('{{course}}', str(student['course']))
            content = content.replace('{{email}}', str(student['email']))
            
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(content.encode('utf-8'))
        except FileNotFoundError:
            self.send_error(404, "edit_student.html not found")

    def redirect(self, location):
        self.send_response(303)
        self.send_header('Location', location)
        self.end_headers()

if __name__ == '__main__':
    print(f"Starting server on port {PORT}...")
    try:
        with socketserver.TCPServer(("", PORT), MyHandler) as httpd:
            print("Server running at http://localhost:8000")
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
