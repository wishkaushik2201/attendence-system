from flask_sqlalchemy import SQLAlchemy

import datetime

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    type = db.Column(db.String(50))
    full_name = db.Column(db.String(100))
    username = db.Column(db.String(50), unique=True)
    email = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(255))
    submitted_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    updated_at = db.Column(db.DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    submitted_users = db.relationship("User", remote_side=[id], backref="submitter")


class Department(db.Model):
    __tablename__ = "departments"

    id = db.Column(db.Integer, primary_key=True)
    department_name = db.Column(db.String(100), unique=True)
    submitted_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    updated_at = db.Column(db.DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    submitter = db.relationship("User", backref="departments")
    students = db.relationship("Student", backref="department")
    courses = db.relationship("Course", backref="department")


class Student(db.Model):
    __tablename__ = "students"

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100))
    department_id = db.Column(db.Integer, db.ForeignKey("departments.id"))
    class_name = db.Column(db.String(50))
    submitted_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True) 
    updated_at = db.Column(db.DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    submitter = db.relationship("User", backref="students")
    attendance_logs = db.relationship("AttendanceLog", backref="student")


class Course(db.Model):
    __tablename__ = "courses"

    id = db.Column(db.Integer, primary_key=True)
    course_name = db.Column(db.String(100))
    department_id = db.Column(db.Integer, db.ForeignKey("departments.id"))
    semester = db.Column(db.String(50))
    class_name = db.Column(db.String(50))
    lecture_hours = db.Column(db.Integer)
    submitted_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    updated_at = db.Column(db.DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    submitter = db.relationship("User", backref="courses")
    attendance_logs = db.relationship("AttendanceLog", backref="course")


class AttendanceLog(db.Model):
    __tablename__ = "attendance_log"

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("students.id"))
    course_id = db.Column(db.Integer, db.ForeignKey("courses.id"))
    present = db.Column(db.Boolean, default=False) # 1 for present, 0 for absent
    submitted_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    updated_at = db.Column(db.DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    submitter = db.relationship("User", backref="attendance_logs")
