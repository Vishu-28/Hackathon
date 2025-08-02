from datetime import datetime
import os
import random
import subprocess
import tempfile
from flask import Flask, jsonify, render_template, request, redirect, url_for, session, flash, make_response
from flask_mysqldb import MySQL
from flask_mail import Mail, Message
import re

app = Flask(__name__)
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'Vishwaja05!!'
app.config['MYSQL_DB'] = 'wt'
app.secret_key = 'xyz'

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = '22eg107c28@anurag.edu.in'
app.config['MAIL_PASSWORD'] = 'Vishu@28'

mail = Mail(app)
mysql = MySQL(app)

otp_storage = {}  # Temporary storage for OTPs

# Function to send OTP email
def send_otp_email(email, otp):
    subject = "Your OTP for Registration"
    body = f"""
    Hi,

    Your OTP for registration is: {otp}

    Please enter this OTP to complete your registration.

    Best regards,
    The Team
    """
    msg = Message(subject, sender=app.config['MAIL_USERNAME'], recipients=[email])
    msg.body = body
    try:
        mail.send(msg)
    except Exception as e:
        print(f"Error sending email: {e}")

# Function to check login using cookies
def check_login():
    user_id = request.cookies.get('user_id')
    if user_id:
        cur = mysql.connection.cursor()
        cur.execute("SELECT username FROM users WHERE id = %s", (user_id,))
        user = cur.fetchone()
        cur.close()
        if user:
            session['logged_in'] = True
            session['username'] = user[0]

# Home route
@app.route('/')
def home():
    check_login()
    logged_in = session.get('logged_in', False)
    cur = mysql.connection.cursor()
    cur.execute("SELECT course_name, description, image_url FROM courses LIMIT 3")
    courses = cur.fetchall()
    cur.close()

    courses_dict = [
        {'course_name': course[0], 'description': course[1], 'image_url': course[2]}
        for course in courses
    ]
    return render_template('home.html', logged_in=logged_in, courses=courses_dict)

# Login route
@app.route('/sign', methods=['GET', 'POST'])
def sign():
    if request.method == 'POST':
        if 'login' in request.form:
            # Login logic
            username = request.form['username']
            password = request.form['password']

            # Check credentials in the database
            cur = mysql.connection.cursor()
            cur.execute("SELECT id FROM users WHERE username = %s AND password = %s", (username, password))
            user = cur.fetchone()
            cur.close()

            if user:
                session['logged_in'] = True
                session['username'] = username

                # Set a persistent cookie
                response = make_response(redirect(url_for('home')))
                response.set_cookie('user_id', str(user[0]), max_age=30 * 24 * 60 * 60)  # 30 days
                return response
            else:
                flash('Invalid username or password', 'danger')
                return render_template('sign.html')

        elif 'signup' in request.form:
            # Signup logic
            username = request.form['username']
            email = request.form['email']
            password = request.form['password']
            confirm_password = request.form['confirm_password']

            # Validate email
            if not re.match(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
                flash('Invalid email address', 'danger')
                return render_template('sign.html')

            # Validate password match
            if password != confirm_password:
                flash('Passwords do not match', 'danger')
                return render_template('sign.html')

            # Generate OTP
            otp = str(random.randint(100000, 999999))
            otp_storage[email] = otp

            # Send OTP to email
            send_otp_email(email, otp)

            session['email'] = email
            session['username'] = username
            session['password'] = password

            flash('An OTP has been sent to your email. Please enter it below to complete registration.', 'info')
            return render_template('otp_verification.html')

    return render_template('sign.html')

@app.route('/verify_otp', methods=['POST'])
def verify_otp():
    if request.method == 'POST':
        entered_otp = request.form['otp']
        email = session.get('email')

        if email and entered_otp == otp_storage.get(email):
            username = session.get('username')
            password = session.get('password')

            # Insert user into the database
            cur = mysql.connection.cursor()
            cur.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    username VARCHAR(100) NOT NULL UNIQUE,
                    password VARCHAR(255) NOT NULL,
                    email VARCHAR(100) NOT NULL UNIQUE,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            mysql.connection.commit()

            cur.execute("INSERT INTO users (username, password, email) VALUES (%s, %s, %s)", (username, password, email))
            mysql.connection.commit()
            cur.close()

            otp_storage.pop(email, None)
            session.pop('email', None)
            session.pop('username', None)
            session.pop('password', None)
            
            flash('Registration successful! Please log in.', 'success')
            return redirect(url_for('sign'))

        flash('Invalid or expired OTP. Please try again.', 'danger')
        return render_template('otp_verification.html')

    return redirect(url_for('sign'))

@app.route('/otp_verification', methods=['GET'])
def otp_verification():
    return render_template('otp_verification.html')


@app.route('/compiler')
def course_detail():
    # Your logic to fetch and render course details
    return render_template('compiler.html')

@app.route('/enroll/<course_name>', methods=['POST'])
def enroll(course_name):
    check_login()
    if not session.get('logged_in'):
        return redirect(url_for('login'))

    username = session.get('username')

    cur = mysql.connection.cursor()
    # Check if user is already enrolled in the course
    cur.execute("SELECT * FROM enrollments WHERE username = %s AND course_name = %s", (username, course_name))
    enrollment = cur.fetchone()

    if enrollment:
        flash(f'You are already enrolled in {course_name}!', 'warning')
        return redirect(url_for('courses'))

    cur.execute("INSERT INTO enrollments (username, course_name) VALUES (%s, %s)", (username, course_name))
    mysql.connection.commit()
    cur.close()

    flash(f'You have been enrolled in {course_name}!', 'success')
    return redirect(url_for('courses'))

@app.route('/courses', methods=['GET', 'POST'])
def courses():
    check_login()
    if not session.get('logged_in'):
        return redirect(url_for('login'))

    cur = mysql.connection.cursor()
    cur.execute("""
        SELECT course_name, description, image_url, roadmap_url, video_url, notes_url 
        FROM courses
    """)
    courses = cur.fetchall()
    cur.close()

    courses_dict = [
        {
            'course_name': course[0],
            'description': course[1],
            'image_url': course[2],
            'roadmap_url': course[3],
            'video_url': course[4],
            'notes_url': course[5]
        }
        for course in courses
    ]
    return render_template('courses.html', courses=courses_dict)

def extract_class_name(code):
    """
    Extracts the class name from Java code.
    This will match the class name regardless of whether it's public or has other modifiers.
    """
    match = re.search(r'class\s+(\w+)', code)
    if match:
        return match.group(1)
    else:
        return "No class found in the code"

@app.route('/execute', methods=['POST'])
def execute_code():
    data = request.json
    if not data or 'code' not in data or 'language' not in data:
        return jsonify({'error': 'Invalid code or language'}), 400

    code = data['code']
    language = data['language']
    
    try:
        if language == 'C':
            file_extension = '.c'
        elif language == 'C++':
            file_extension = '.cpp'
        elif language == 'Java':
            file_extension = '.java'
        elif language == 'Python':
            file_extension = '.py'
        elif language == 'JavaScript':
            file_extension = '.js'
        else:
            return jsonify({'error': 'Unsupported language'}), 400
        
        temp_file = tempfile.NamedTemporaryFile(suffix=file_extension, delete=False)
        temp_file.write(code.encode())
        temp_file.close()

        if language == 'Python':
            command = ['python', temp_file.name]
        elif language == 'JavaScript':
            command = ['node', temp_file.name]
        elif language == 'C++':
            compile_command = ['g++', temp_file.name, '-o', temp_file.name + '.out']
            compile_process = subprocess.run(compile_command, capture_output=True, text=True)
            if compile_process.returncode != 0:
                os.remove(temp_file.name)
                return jsonify({'error': compile_process.stderr}), 400
            command = [temp_file.name + '.out']
        elif language == 'Java':
            # Java compilation
            compile_command = ['javac', temp_file.name]
            compile_process = subprocess.run(compile_command, capture_output=True, text=True)
            if compile_process.returncode != 0:
                os.remove(temp_file.name)
                return jsonify({'error': compile_process.stderr}), 400
            
            # Extract the class name from the Java code
            class_name = extract_class_name(code)
            if not class_name:
                os.remove(temp_file.name)
                return jsonify({'error': 'No class found in the code'}), 400

            # Execute the Java program
            command = ['java', '-cp', os.path.dirname(temp_file.name), class_name]

        elif language == 'C':
            compile_command = ['gcc', temp_file.name, '-o', temp_file.name + '.out']
            compile_process = subprocess.run(compile_command, capture_output=True, text=True)
            if compile_process.returncode != 0:
                os.remove(temp_file.name)
                return jsonify({'error': compile_process.stderr}), 400
            command = [temp_file.name + '.out']

        process = subprocess.run(command, capture_output=True, text=True)
        output = process.stdout or process.stderr

        os.remove(temp_file.name)
        return jsonify({'output': output})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

    
@app.route('/profile', methods=['GET', 'POST'])
def profile():
    check_login()
    if not session.get('logged_in'):
        return redirect(url_for('login'))

    username = session.get('username')
    cur = mysql.connection.cursor()

    # User details
    cur.execute("SELECT username, email, created_at FROM users WHERE username = %s", (username,))
    user = cur.fetchone()

    # Enrolled courses
    cur.execute("""
        SELECT c.course_name, c.description, c.image_url, e.progress 
        FROM enrollments e 
        JOIN courses c ON e.course_name = c.course_name 
        WHERE e.username = %s
    """, (username,))
    enrolled_courses = cur.fetchall()
    cur.close()

    enrolled_courses_list = [
        {'course_name': course[0], 'description': course[1], 'image_url': course[2], 'progress': course[3]}
        for course in enrolled_courses
    ]

    user_dict = {'username': user[0], 'email': user[1], 'created_at': user[2]}

    return render_template('profile.html', user=user_dict, enrolled_courses=enrolled_courses_list)

@app.route('/get_quiz_script', methods=['GET'])
def get_quiz_script():
    course_name = request.args.get('course_name')
    quiz_scripts = {
        'Python': 'python_quiz.js',
        'JavaScript': 'javascript_quiz.js',
        'C++': 'cpp_quiz.js',
        'Java': 'java_quiz.js',
        'C': 'c_quiz.js'
    }
    
    quiz_script = quiz_scripts.get(course_name, None)
    if quiz_script:
        return jsonify({'quiz_script': quiz_script})
    return jsonify({'quiz_script': None})


# Change password route
@app.route('/change_password', methods=['POST'])
def change_password():
    check_login()
    if not session.get('logged_in'):
        return redirect(url_for('login'))

    username = session.get('username')
    current_password = request.form['current_password']
    new_password = request.form['new_password']
    confirm_new_password = request.form['confirm_new_password']

    cur = mysql.connection.cursor()
    cur.execute("SELECT password FROM users WHERE username = %s", (username,))
    user_password = cur.fetchone()[0]

    if current_password != user_password:
        error = "Incorrect current password"
        return redirect(url_for('profile', error=error))

    if new_password != confirm_new_password:
        error = "Passwords do not match"
        return redirect(url_for('profile', error=error))

    cur.execute("UPDATE users SET password = %s WHERE username = %s", (new_password, username))
    mysql.connection.commit()
    cur.close()

    flash("Password changed successfully!", "success")
    return redirect(url_for('profile'))



@app.route('/about',methods=['GET','POST'])
def about():
    return render_template('about.html')
# Logout route
@app.route('/logout')
def logout():
    session.clear()  # Clear all session data
    response = make_response(redirect(url_for('home')))
    response.set_cookie('user_id', '', expires=0)
    
    return response

@app.route('/course_detail/<course_name>', methods=['GET'])
def course_det(course_name):
    cur = mysql.connection.cursor()
    cur.execute("SELECT video_url FROM courses WHERE course_name = %s", (course_name,))
    course = cur.fetchone()
    cur.close()

    if course:
        video_url = course[0]
        return render_template('course_detail.html', video_url=video_url, course_name=course_name)
    else:
        return "Course not found", 404

@app.route('/quiz/<course_name>', methods=['GET'])
def quiz(course_name):
    quiz_scripts = {
        'Python': 'pythonquiz.js',
        'JavaScript': 'javascript.js',
        'C++': 'cpp.js',
        'Java': 'javaquiz.js',
        'C': 'cquiz.js'
    }
    
    quiz_script = quiz_scripts.get(course_name, None)
    if quiz_script:
        return render_template('quiz.html', quiz_script=quiz_script)
    return "Quiz not found", 404

if __name__ == '__main__':
    app.run(debug=True)
