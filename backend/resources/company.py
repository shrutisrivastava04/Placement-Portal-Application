from flask_restful import Resource
from flask import request
from flask_jwt_extended import get_jwt_identity
from werkzeug.security import generate_password_hash
from datetime import datetime

from models import (db, User, Company, Student, UserRole, ApprovalStatus, CompanyStatus, 
                    JobPosition, Application, ApplicationStatus, Placement, JobStatus)
from utils.auth import company_required
from utils.cache import cache

class CompanyRegister(Resource):
    def post(self):
        data = request.get_json()
        
        username = data.get("username")
        email = data.get("email")
        password = data.get("password")
        company_name = data.get("company_name")
        industry = data.get("industry")
        location = data.get("location")
        description = data.get("description")
        
        if not all([username, email, password, company_name]):
            return {
                "message" : "Please fill all required fields."
            }, 400
            
        if User.query.filter_by(email=email).first():
            return {
                "message" : "Email already exists!"
            }, 409
        
        if User.query.filter_by(username=username).first():
            return {
                "message" : "Username already exists!"
            }, 409
        
        user = User(username=username, email=email, 
                    password=generate_password_hash(password), 
                    role=UserRole.COMPANY)
        
        
        db.session.add(user)
        db.session.flush()
    
        company = Company(user_id=user.id, company_name=company_name, 
                        industry=industry, location=location, 
                        description=description, 
                        approval_status=ApprovalStatus.PENDING,
                        status=CompanyStatus.ACTIVE)
        
        db.session.add(company)
        db.session.commit()
        
        return {
            "message" : "Company Registration Successful! Waiting for Admin Approval."
        }, 201

class CompanyDashboard(Resource):
    @company_required
    
    def get(self):
        user = db.session.get(User, int(get_jwt_identity()))
        company = user.company
        jobs = JobPosition.query.filter_by(company_id=company.id).all()
        
        total_jobs = len(jobs)
        
        total_applications = Application.query.join(JobPosition).filter(
            JobPosition.company_id == company.id
        ).count()
        
        shortlisted = Application.query.join(JobPosition).filter(
            JobPosition.company_id == company.id,
            Application.status == ApplicationStatus.SHORTLISTED
        ).count()
        
        selected = Application.query.join(JobPosition).filter(
            JobPosition.company_id == company.id,
            Application.status == ApplicationStatus.SELECTED
        ).count()
        
        return {
            "company": company.company_name,
            "total_jobs": total_jobs,
            "total_applications": total_applications,
            "shortlisted": shortlisted,
            "selected" : selected
        }, 200
        
class ViewApplicants(Resource):
    @company_required
    
    def get(self, id):
        user = db.session.get(User, int(get_jwt_identity()))
        company = user.company
        job = db.session.get(JobPosition, id)
        
        if job is None:
            return {
                "message": "Job Not Found!"
            }, 404
        
        if job.company_id != company.id:
            return {
                "message": "Unauthorized!"
            }, 403
        
        applications = job.applications
        result = []
        
        for application in applications:
            result.append({
                "application_id": application.id,
                "student_id": application.student.id,
                "student_name": application.student.student_name,
                "roll_no": application.student.roll_no,
                "branch": application.student.branch,
                "cgpa": application.student.cgpa,
                "skills": application.student.skills,
                "resume": application.student.resume,
                "status": application.status.value,
                "feedback": application.feedback,
                "interview_date": (str(application.interview_date) if application.interview_date else None)
            })
            
        return result, 200
    
class ShortlistApplicant(Resource):
    @company_required
    
    def put(self, application_id):
        user = db.session.get(User, int(get_jwt_identity()))
        company = user.company
        application=db.session.get(Application, application_id)
        
        if application is None:
            return {
                "message": "Application not found!"
            }, 404
        
        if application.job_position.company_id != company.id:
            return {
                "message" : "Unauthorized!"
            }, 403
        
        data = request.get_json()
            
        application.status=ApplicationStatus.SHORTLISTED
        application.feedback = data.get("feedback")
        db.session.commit()
        cache.clear()
        
        return {
            "message": "Student shortlisted successfully!"
        }, 200

class RejectApplicant(Resource):
    @company_required
    
    def put(self, application_id):
        user = db.session.get(User, int(get_jwt_identity()))
        company = user.company
        application=db.session.get(Application, application_id)
        
        if application is None:
            return {
                "message": "Application not found!"
            }, 404
        
        if application.job_position.company_id != company.id:
            return {
                "message" : "Unauthorized!"
            }, 403
            
        data = request.get_json()
            
        application.status = ApplicationStatus.REJECTED
        application.feedback = data.get("feedback")
        db.session.commit()
        cache.clear()
        
        return {
            "message": "Application rejected!"
        }, 200
        
class SelectApplicant(Resource):
    @company_required
    
    def put(self, application_id):
        user = db.session.get(User, int(get_jwt_identity()))
        company = user.company
        application=db.session.get(Application,application_id)
        
        if application is None:
            return {
                "message": "Application not found!"
            }, 404
            
        if application.job_position.company_id != company.id:
            return {
                "message" : "Unauthorized!"
            }, 403
        
        if application.status == ApplicationStatus.SELECTED:
            return {
                "message" : "Student is already selected!"
            }, 400
        
        if application.status == ApplicationStatus.REJECTED:
            return {
                "message" : "Rejected candidates cannot be selected."
            }, 400
            
        existing_placement = Placement.query.filter_by(
            student_id=application.student_id,
            job_position_id=application.job_position.id
        ).first()
        
        if existing_placement:
            return {
                "message" : "Placement record already exists!"
            }, 400
            
        application.status=ApplicationStatus.SELECTED
        
        data = request.get_json()
        joining_date = data.get("joining_date")
        
        if not joining_date:
            return{
                "message" : "Joining date is required."
            }, 400
            
        placement = Placement(
            student_id=application.student_id,
            company_id=application.job_position.company_id,
            job_position_id=application.job_position.id,
            salary=application.job_position.salary,
            joining_date=datetime.strptime(joining_date, "%Y-%m-%d").date()
        )
        
        db.session.add(placement)
        db.session.commit()
        cache.clear()
        
        return {
            "message": "Student selected successfully."
        }, 200
        
class CloseCompanyJob(Resource):
    @company_required
    
    def put(self,id):
        user = db.session.get(User, int(get_jwt_identity()))
        company = user.company
        job = db.session.get(JobPosition,id)
        
        if job is None:
            return {
                "message": "Job Not Found!"
            }, 404
        
        if job.company_id != company.id:
            return {"message": "Unauthorized!"}, 403
        
        job.status=JobStatus.CLOSED
        db.session.commit()
        cache.clear()
        
        return{
            "message": "Job closed successfully!"
        }, 200
        
class ScheduleInterview(Resource):
    @company_required
    
    def put(self, application_id):
        user = db.session.get(User, int(get_jwt_identity()))
        company = user.company
        application = db.session.get(Application, application_id)
        
        if application is None:
            return {
                "message": "Application not found!"
            }, 404
            
        if application.job_position.company_id != company.id:
            return {
                "message" : "Unauthorized!"
            }, 403
            
        data=request.get_json()
        date = data.get("interview_date")
        
        if not date:
            return{
                "message": "Interview date is required"
            }, 400
            
        application.interview_date=datetime.strptime(data['interview_date'], "%Y-%m-%d %H:%M")
        application.status=ApplicationStatus.INTERVIEW
        
        db.session.commit()
        
        return {
            "message": "Interview scheduled successfully!"
        }, 200

class ViewStudentProfile(Resource):
    @company_required
    
    def get(self, student_id):
        user = db.session.get(User, int(get_jwt_identity()))
        company = user.company
        student = db.session.get(Student, student_id)
        
        if student is None:
            return {
                "message": "Student not found!"
            }, 404
            
        application = Application.query.join(JobPosition).filter(
            Application.student_id == student.id,
            JobPosition.company_id == company.id
        ).first()
        
        if application is None:
            return {
                "message": "Unauthorized!"
            }, 403
            
        return {
            "id": student.id,
            "student_name": student.student_name,
            "roll_no": student.roll_no,
            "branch": student.branch,
            "cgpa": student.cgpa,
            "skills": student.skills,
            "bio": student.bio,
            "contact": student.contact,
            "gender": student.gender,
            "age": student.age,
            "resume": student.resume,
            "passing_year": student.passing_year
        }, 200
