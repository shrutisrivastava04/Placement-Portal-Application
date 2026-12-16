from flask import request
from flask_restful import Resource
from flask_jwt_extended import jwt_required
from sqlalchemy import or_
from utils.auth import admin_required
from utils.cache import cache

from models import db, Student, Company, Application, JobPosition, ApprovalStatus, CompanyStatus, StudentStatus, JobStatus

class AdminDashboard(Resource):
    @admin_required
    @cache.cached(timeout=300)
    
    def get(self):
        
        return {
            "total_students" : Student.query.count(),
            "total_companies" : Company.query.count(),
            "total_jobs": JobPosition.query.count(),
            "total_applications" : Application.query.count()
        }, 200

class CompanyList(Resource):
    @admin_required
    
    def get(self):
        companies = Company.query.all()
        result = []
        
        for company in companies:
            result.append({
                "id": company.id,
                "company_name": company.company_name,
                "email": company.user.email,
                "industry": company.industry,
                "location": company.location,
                "approval_status": company.approval_status.value,
                "status":company.status.value
            })
            
        return result, 200
    
class ApproveCompany(Resource):
    @jwt_required()
    @admin_required
    
    def put(self, id):
        company = db.session.get(Company, id)
        
        if company is None:
            return {
                "message": "Company Not Found."
            }, 404
            
        company.approval_status = ApprovalStatus.APPROVED
        db.session.commit()
        cache.clear()
        
        return {
            "message" : "Company Approval Process Successful!"
        }, 200
        
class BlacklistCompany(Resource):
    @admin_required
    
    def put(self, id):
        company = db.session.get(Company, id)
        
        if company is None:
            return {
                "message" : "Company Not Found!"
            }, 404
            
        if company.status == CompanyStatus.BLACKLISTED:
            company.status = CompanyStatus.ACTIVE
            message = "Company removed from blacklist."
        else:
            company.status = CompanyStatus.BLACKLISTED
            message = "Company blacklisted successfully!"
        
        db.session.commit()
        
        return {
            "message" : message
        }, 200
        
class DeactivateCompany(Resource):
    @admin_required
    
    def put(self, id):
        company = db.session.get(Company, id)
        
        if company is None:
            return {
                "message" : "Company Not Found!"
            }, 404
            
        if company.status == CompanyStatus.DEACTIVATED:
            company.status = CompanyStatus.ACTIVE
            message = "Company activated successfully!"
        else:
            company.status = CompanyStatus.DEACTIVATED
            message = "Company deactivated successfully!"
        
        db.session.commit()
        
        return {
            "message" : message
        }, 200
        
class DeleteCompany(Resource):
    @admin_required
    
    def delete(self, id):
        company = db.session.get(Company, id)
        
        if company is None:
            return {
                "message" : "Company Not Found!"
            }, 404
        
        db.session.delete(company)
        db.session.commit()
        
        return {
            "message" : "Company deleted successfully!"
        }, 200        
class StudentList(Resource):
    @admin_required
    
    def get(self):
        students = Student.query.all()
        result = []
        
        for student in students:
            result.append({
                "id": student.id,
                "username": student.student_name,
                "roll_no": student.roll_no,
                "email": student.user.email,
                "branch": student.branch,
                "cgpa": student.cgpa,
                "status": student.status.value
            })
        
        return result, 200
    
class BlacklistStudent(Resource):
    @admin_required
    
    def put(self, id):
        student = db.session.get(Student, id)
        
        if student is None:
            return {
                "message" : "Student Not Found!"
            }, 404
            
        if student.status == StudentStatus.BLACKLISTED:
            student.status = StudentStatus.ACTIVE
            message = "Student removed from blacklist!"
        else:
            student.status = StudentStatus.BLACKLISTED
            message = "Student blacklisted successfully!"
            
        db.session.commit()
        cache.clear()
        
        return {
            "message": message
        }, 200
        
class DeactivateStudent(Resource):
    @admin_required
    
    def put(self, id):
        student = db.session.get(Student, id)
        
        if student is None:
            return {
                "message" : "Student Not Found!"
            }, 404
            
        if student.status == StudentStatus.DEACTIVATED:
            student.status = StudentStatus.ACTIVE
            message = "Student activated successfully!"
        else:
            student.status = StudentStatus.DEACTIVATED
            message = "Student deactivated successfully!"
        
        db.session.commit()
        cache.clear()
        
        return {
            "message": message
        }, 200
        
class SearchStudents(Resource):
    @admin_required
    
    def get(self):
        keyword = request.args.get("q")
        
        if not keyword:
            return{
                "message" : "Please provide a search keyword!"
            }, 400
        
        students = Student.query.filter(
            or_(
                Student.student_name.ilike(f"%{keyword}%"),
                Student.roll_no.ilike(f"%{keyword}%"),
                Student.id.ilike(f"%{keyword}%"),
                Student.contact.ilike(f"%{keyword}%")
            )
        ).all()
        
        if not students:
            return {
                "message": []
            }, 200
        result = []
        
        for student in students:
            result.append({
                "id" : student.id,
                "student_name": student.student_name,
                "username": student.user.username,
                "email": student.user.email,
                "roll_no": student.roll_no,
                "contact" : student.contact,
                "branch": student.branch,
                "cgpa": student.cgpa,
                "status": student.status.value
            })
        
        return result, 200
    
class SearchCompanies(Resource):
    @admin_required
    def get(self):
        keyword = request.args.get("q")
        
        if not keyword:
            return {
                "message": "Please provide a search keyword!"
            }, 400
            
        companies = Company.query.filter(
            or_(
                Company.company_name.ilike(f"%{keyword}%"),
                Company.industry.ilike(f"%{keyword}%"),
                Company.location.ilike(f"%{keyword}%")
            )
        ).all()
            
        if not companies:
            return [], 200
        
        result=[]
        
        for company in companies:
            result.append({
                "id": company.id,
                "company_name": company.company_name,
                "industry": company.industry,
                "location": company.location,
                "approval_status": company.approval_status.value,
                "status": company.status.value
            })
            
        return result, 200
    
class JobList(Resource):
    @admin_required
    
    def get(self):
        jobs = JobPosition.query.all()
        result = []
        
        for job in jobs:
            result.append({
                "id": job.id,
                "company": job.company.company_name,
                "job_title": job.job_title,
                "job_description" : job.job_description,
                "location": job.location,
                "job_type": job.job_type.value,
                "work_mode": job.work_mode.value,
                "salary": job.salary,
                "openings": job.openings,
                "min_cgpa": job.min_cgpa,
                "eligible_branches": job.eligible_branches,
                "passing_year": job.passing_year,
                "skills_required": job.skills_required,
                "status": job.status.value,
                "deadline": str(job.deadline)
            })
        return result, 200
    
class ApproveJob(Resource):
    @admin_required
    
    def put(self, id):
        job = db.session.get(JobPosition, id)
        
        if job is None:
            return {
                "message": "Job Not Found."
            }, 404
        
        job.status = JobStatus.APPROVED
        db.session.commit()
        cache.clear()
        
        return {
            "message": "Job Approved Successfully!"
        }, 200
        
class CloseJob(Resource):
    @admin_required
    
    def put(self, id):
        job = db.session.get(JobPosition, id)
        
        if job is None:
            return {
                "message" : "Job Not Found!"
            }, 404
            
        job.status = JobStatus.CLOSED
        db.session.commit()
        
        return {
            "message": "Job Closed Successfully!"
        }, 200
        
class DeleteJob(Resource):
    @admin_required
    
    def delete(self, id):
        job = db.session.get(JobPosition, id)
        
        if job is None:
            return {
                "message": "Job not found!"
            }, 404
        
        db.session.delete(job)
        db.session.commit()
        
        return {
            "message" : "Job deleted successfully!"
        }, 200
class ApplicationList(Resource):
    @admin_required
    
    def get(self):
        applications = Application.query.all()
        result = []
        
        for application in applications:
            result.append({
                "id": application.id,
                "student_name": application.student.student_name,
                "roll_no": application.student.roll_no,
                "branch" : application.student.branch,
                "company": application.job_position.company.company_name,
                "job_title": application.job_position.job_title,
                "status": application.status.value,
                "application_date": str(application.application_date),
                "interview_date": (str(application.interview_date) if application.interview_date else None),
                "feedback": application.feedback,
                "resume": application.student.resume
            })
        return result, 200

class StudentProfile(Resource):
    @admin_required
    def get(self, id):
        student = db.session.get(Student, id)
        
        if student is None:
            return {
                "message": "Student not found!"
            }, 404
            
        return {
            "id": student.id,
            "student_name": student.student_name,
            "email": student.user.email,
            "username": student.user.username,
            "roll_no": student.roll_no,
            "branch": student.branch,
            "cgpa": student.cgpa,
            "skills": student.skills,
            "bio": student.bio,
            "contact": student.contact,
            "gender": student.gender,
            "age": student.age,
            "resume": student.resume,
            "status": student.status.value,
            "passing_year": student.passing_year
        }, 200
