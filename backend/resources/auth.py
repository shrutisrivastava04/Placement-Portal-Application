from flask_restful import Resource
from flask import request
from flask_jwt_extended import create_access_token
from werkzeug.security import check_password_hash

from models import User, UserRole, ApprovalStatus


class Login(Resource):
    def post(self):
        data = request.get_json()
        
        email = data.get("email")
        password = data.get("password")
        
        if not email or not password:
            return {
                "message" : "Email and password are required."
            }, 400
        
        user = User.query.filter_by(email=email).first()
        
        if user is None:
            return {
                "message": "User does not exist."
            }, 404
            
        if not check_password_hash(user.password, password):
            return {
                "message" : "Invalid Password!"
            }, 401
        
        if user.role == UserRole.COMPANY:
            if user.company is None:
                return {
                    "message": "Company profile missing!"
                }, 404
            if user.company.approval_status != ApprovalStatus.APPROVED:
                return {
                    "message" : "Approval Pending for your Company!"
                }, 403
            
        access_token = create_access_token(identity=str(user.id), additional_claims={"role": user.role.value})
        
        return {
            "message": "Login successful.",
            "access_token": access_token,
            "role": user.role.value,
            "username": user.username
        }, 200
