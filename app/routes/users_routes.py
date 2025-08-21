# app/routes/student_routes.py
# Username: admin
# Password: rlamA6g7xoY
from flask import Blueprint, request, jsonify
from ..models import db, Student, Department,User,Course, AttendanceLog
from werkzeug.security import check_password_hash, generate_password_hash

users_bp = Blueprint('users', __name__, url_prefix='/users')

@users_bp.route('/department', methods=['POST'])
def department_add():
    
    try:
        data = request.json

        # Required fields
        department_name = data.get("department_name")
        submitted_by = data.get("submitted_by")  # optional

        if not all([department_name,submitted_by]):
            return jsonify({"error": "Missing required fields"}), 400

        # Check if department exists
        
        # Create Department
        add_department = Department(
            department_name=department_name,
            submitted_by=submitted_by
        )
        db.session.add(add_department)
        db.session.commit()

        return jsonify({"message": "Department added successfully"}), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500
    
@users_bp.route('/register', methods=['POST'])
def register():
    try:
        data = request.json
        username = data.get("username")
        full_name = data.get("full_name")
        email = data.get("email")
        password = data.get("password")
        user_type = data.get("type", "user")  # optional: default 'user'

        if not all([username, full_name, email, password]):
            return jsonify({"error": "Missing required fields"}), 400

        # Check if username or email already exists
        if User.query.filter((User.username == username) | (User.email == email)).first():
            return jsonify({"error": "Username or email already exists"}), 400

        hashed_password = generate_password_hash(password)

        new_user = User(
            username=username,
            full_name=full_name,
            email=email,
            password=hashed_password,
            type=user_type
        )
        db.session.add(new_user)
        db.session.commit()

        return jsonify({"message": "User registered successfully", "user_id": new_user.id}), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500


# Login route
@users_bp.route('/login', methods=['POST'])
def login():
    # print(request.json)
    try:
        data = request.json
        username = data.get("username")
        password = data.get("password")

        if not all([username, password]):
            return jsonify({"error": "Missing username or password"}), 400

        user = User.query.filter_by(username=username).first()

        if not user or not check_password_hash(user.password, password):
            return jsonify({"error": "Invalid username or password"}), 401

        # Successful login: return user_id
        return jsonify({"message": "Login successful", "user_id": user.id}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500
    

@users_bp.route('/course', methods=['POST'])
def course_add():
    
    try:
        data = request.json
        course_name = data.get("course_name")
        department_id = data.get("department_id")
        semester = data.get("semester")
        class_name = data.get("class_name")
        lecture_hours = data.get("lecture_hours")
        submitted_by = data.get("submitted_by")  # optional
        # Required fields

        if not all([course_name,submitted_by]):
            return jsonify({"error": "Missing required fields"}), 400

        # Check if department exists
        
        # Create course
        addCourse = Course(
            course_name = course_name,
            department_id = department_id,
            semester = semester,
            lecture_hours = lecture_hours,
            submitted_by = submitted_by,
        )
        db.session.add(addCourse)
        db.session.commit()

        return jsonify({"message": "Course added successfully"}), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500

    