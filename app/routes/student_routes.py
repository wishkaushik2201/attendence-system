# app/routes/student_routes.py
from flask import Blueprint, request, jsonify
from ..models import db, Student, Department, AttendanceLog, Course

student_bp = Blueprint('student', __name__, url_prefix='/students')

@student_bp.route('/add', methods=['POST'])
def add_student():

    try:
        data = request.json

        # Required fields
        full_name = data.get("full_name")
        department_id = data.get("department_id")
        class_name = data.get("class_name")
        submitted_by = data.get("submitted_by")  # optional

        if not all([full_name, department_id, class_name]):
            return jsonify({"error": "Missing required fields"}), 400

        # Check if department exists
        department = Department.query.get(department_id)
        if not department:
            return jsonify({"error": "Department not found"}), 404

        # Create student
        new_student = Student(
            full_name=full_name,
            department_id=department_id,
            class_name=class_name,
            submitted_by=submitted_by
        )
        db.session.add(new_student)
        db.session.commit()

        return jsonify({
            "message": "Student added successfully",
            "student": {
                "id": new_student.id,
                "full_name": new_student.full_name,
                "department": department.department_name,
                "class_name": new_student.class_name
            }
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500
@student_bp.route('/attendence_log', methods=['POST'])
def attendence_log():
    
    try:
        data = request.json

        # Required fields
        student_id = data.get("student_id")
        course_id = data.get("course_id")
        present = data.get("present")
        submitted_by = data.get("submitted_by")  # optional
        course = Course.query.get(course_id)
        if not course:
            return jsonify({"error": "Course not found"}), 404
        if not all([student_id,course_id,submitted_by]):
            return jsonify({"error": "Missing required fields"}), 400

        # Check if department exists
        
        # Mark attendance
        attendenceLog = AttendanceLog(
            student_id = student_id,
            course_id = course_id,
            present = present,
            submitted_by = submitted_by,
        )
        db.session.add(attendenceLog)
        db.session.commit()

        return jsonify({"message": "Attendence Mark successfully"}), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500