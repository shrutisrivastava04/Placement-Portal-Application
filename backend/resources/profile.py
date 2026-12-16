from flask import request
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity

from models import db, User
from utils.auth import student_required

class Profile(Resource):
    @jwt_required()
    
    def get(self):
        user = db.session.get(User, int(get_jwt_identity()))
        
        if user is None:
            return {
                "message" : "User not found!"
            }, 404
            
        return {
            "id" : user.id,
            "username" : user.username,
            "email" : user.email,
            "role" : user.role.value
        }, 200
        
class UpdateStudentProfile(Resource):
    @student_required
    
    def put(self):
        user = db.session.get(User, int(get_jwt_identity()))
        student = user.student
        
        data = request.get_json()
        
        student.student_name = data.get("student_name", student.student_name)
        student.branch = data.get("branch", student.branch)
        student.contact = data.get("contact", student.contact)
        student.bio = data.get("bio", student.bio)
        student.cgpa = data.get("cgpa", student.cgpa)
        student.skills = data.get("skills", student.skills)
        student.gender = data.get("gender", student.gender)
        student.age = data.get("age", student.age)
        student.resume = data.get("resume", student.resume)
        student.passing_year = data.get("passing_year", student.passing_year)
        
        db.session.commit()
        
        return {
            "message": "Profile updated successfully!"
        }, 200
