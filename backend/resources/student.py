from flask_restful import Resource
from flask import request
from werkzeug.security import generate_password_hash
from models import db, User, Student, UserRole, StudentStatus

class StudentRegister(Resource):
    def post(self):
        data = request.get_json()
        
        username = data.get("username")
        email = data.get("email")
        password = data.get("password")
        student_name = data.get("student_name")
        roll_no = data.get("roll_no")
        branch = data.get("branch")
        contact = data.get("contact")
        cgpa = data.get("cgpa")
        passing_year = data.get("passing_year")
        
        if not all([username, email, password, student_name, 
                    roll_no, branch, contact, cgpa, passing_year]):
            return{
                "message": "Please fill all the required fields!"
            }, 400
            
        if User.query.filter_by(email=email).first():
            return {
                "message" : "Email already exists!"
            }, 409
            
        if Student.query.filter_by(roll_no=roll_no).first():
            return {
                "message" : "Roll number already exists!"
            }, 409
        
        user = User(username=username, email=email, 
                    password=generate_password_hash(password), 
                    role=UserRole.STUDENT)
        
        db.session.add(user)
        db.session.flush()
        
        student = Student(user_id=user.id, student_name=student_name, roll_no=roll_no, branch=branch,
                        contact=contact, cgpa=cgpa, passing_year=passing_year, status=StudentStatus.ACTIVE)
        
        db.session.add(student)
        db.session.commit()
        
        return {
            "message" : "Student Registration Successful!"
        }, 201
