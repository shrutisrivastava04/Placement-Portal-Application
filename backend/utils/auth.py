from functools import wraps
from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity

from models import User, UserRole, db, Company, ApprovalStatus

def role_required(role):
    def decorator(fn):
        
        @wraps(fn)
        def wrapper(*args, **kwargs):
            verify_jwt_in_request()
            
            user = db.session.get(User, int(get_jwt_identity()))
            
            if user is None:
                return {
                    "message" : "User not found."
                }, 404
            
            if user.role != role:
                return {
                    "message" : f"{role.value.capitalize()} access required."
                }, 403
                
            return fn(*args, **kwargs)
        return wrapper
    return decorator

def admin_required(fn):
    return role_required(UserRole.ADMIN)(fn)

def student_required(fn):
    return role_required(UserRole.STUDENT)(fn)

def company_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        verify_jwt_in_request()
        
        user = db.session.get(User, int(get_jwt_identity()))
        
        if user is None:
            return{
                "message" : "User not found."
            }, 404
        if user.role != UserRole.COMPANY:
            return {
                "message" : "Access denied."
            }, 403
            
        company = Company.query.filter_by(user_id=user.id).first()
        
        if company is None:
            return {
                "message": "Company profile not found!"
            }, 404
        
        if company.approval_status != ApprovalStatus.APPROVED:
            return {
                "message" : "Your company is waiting for admin approval."
            }, 403
        
        return fn(*args, **kwargs)
    
    return wrapper
