from flask import request
from flask_restful import Resource
from flask_jwt_extended import get_jwt_identity
from sqlalchemy import or_

from models import (db, User, Company, CompanyStatus, JobPosition, JobStatus, 
                    Application, ApplicationStatus, ApprovalStatus, Placement)
from utils.auth import student_required
from utils.cache import cache

def is_student_eligible(student, job):
    branch_list = []
    
    if job.eligible_branches:
        branch_list = [
            branch.strip().lower() for branch in job.eligible_branches.split(",")
        ]
    
    branch_ok = (not branch_list or student.branch.lower() in branch_list)
    cgpa_ok = (job.min_cgpa is None or student.cgpa >= job.min_cgpa)
    year_ok = (student.passing_year == job.passing_year)
    
    return branch_ok and cgpa_ok and year_ok

class AvailableJobs(Resource):
    @student_required
    
    def get(self):
        user = db.session.get(User, int(get_jwt_identity()))
        student = user.student
        
        jobs = JobPosition.query.join(Company).filter(
            JobPosition.status == JobStatus.APPROVED,
            Company.approval_status == ApprovalStatus.APPROVED,
            Company.status == CompanyStatus.ACTIVE
        ).all()
        
        result = []
        
        for job in jobs:
            if is_student_eligible(student, job):
                result.append({
                    "id": job.id,
                    "company": job.company.company_name,
                    "job_title": job.job_title,
                    "location": job.location,
                    "job_type": job.job_type.value,
                    "work_mode": job.work_mode.value,
                    "salary": job.salary,
                    "deadline": str(job.deadline)
                })
            
        return result, 200
    
class SearchJobs(Resource):
    @student_required
    
    def get(self):
        user = db.session.get(User, int(get_jwt_identity()))
        student = user.student
        keyword = request.args.get("q")
        
        if not keyword:
            return {
                "message": "Please enter a search keyword."
            }, 400
        
        jobs = JobPosition.query.join(Company).filter(
            JobPosition.status == JobStatus.APPROVED,
            Company.approval_status == ApprovalStatus.APPROVED,
            Company.status == CompanyStatus.ACTIVE,
            or_(
                JobPosition.job_title.ilike(f"%{keyword}%"),
                JobPosition.skills_required.ilike(f"%{keyword}%"),
                JobPosition.location.ilike(f"%{keyword}%"),
                Company.company_name.ilike(f"%{keyword}%")
            )
        ).all()
        
        result = []
        
        for job in jobs:
            if is_student_eligible(student, job):
                result.append({
                    "id": job.id,
                    "company": job.company.company_name,
                    "job_title": job.job_title,
                    "location": job.location,
                    "job_type": job.job_type.value,
                    "skills_required": job.skills_required,
                    "deadline": str(job.deadline)
                })
        
        return result, 200
    
class ApplyJob(Resource):
    @student_required
    
    def post(self, id):
        user = db.session.get(User, int(get_jwt_identity()))
        student = user.student
        
        job = db.session.get(JobPosition, id)
        if job is None:
            return {
                "message" : "Job Not Found!"
            }, 404
        
        if (
            job.status != JobStatus.APPROVED or
            job.company.approval_status != ApprovalStatus.APPROVED or
            job.company.status != CompanyStatus.ACTIVE
        ):
            return {
                "message" : "This job is not available"
            }, 400
            
        if not is_student_eligible(student, job):
            return {
                "message": "You are not eligible for this job."
            }, 403
        
        existing = Application.query.filter_by(
            student_id = student.id,
            job_position_id = job.id
        ).first()
        
        if existing:
            return {
                "message": "You have already applied for a job!"
            }, 400
            
        application = Application(student_id = student.id, job_position_id = job.id, status=ApplicationStatus.APPLIED)
        
        db.session.add(application)
        db.session.commit()
        cache.clear()
        
        return {
            "message" : "Application submitted successfully!"
        }, 201
        
class MyApplications(Resource):
    @student_required
    
    def get(self):
        user = db.session.get(User, int(get_jwt_identity()))
        student = user.student
        applications = Application.query.filter_by(student_id=student.id).all()
        
        result = []
        
        for application in applications:
            result.append({
                "application_id": application.id,
                "company": application.job_position.company.company_name,
                "job_title": application.job_position.job_title,
                "status": application.status.value,
                "applied_on": str(application.application_date),
                "interview_date": (str(application.interview_date) if application.interview_date else None),
                "feedback" : application.feedback
            })
            
        return result, 200

class PlacementConfirmation(Resource):
    @student_required
    
    def get(self):
        user = db.session.get(User, int(get_jwt_identity()))
        student = user.student
        placement = Placement.query.filter_by(student_id=student.id).all()
        
        if not placement:
            return {
                "message": "No placement record found."
            }, 404
        
        result = []
        
        for p in placement:
            result.append({
                "company": p.company.company_name,
                "job_title": p.job_position.job_title,
                "salary": p.salary,
                "joining_date": (str(p.joining_date) if p.joining_date else None),
                "placed_on": str(p.placed_on)
            })
        
        return result, 200
    
class StudentDashboard(Resource):
    @student_required
    
    def get(self):
        user = db.session.get(User, int(get_jwt_identity()))
        student = user.student
        
        approved_jobs = JobPosition.query.join(Company).filter(
            JobPosition.status == JobStatus.APPROVED,
            Company.approval_status == ApprovalStatus.APPROVED,
            Company.status == CompanyStatus.ACTIVE
        ).count()
        
        eligible_jobs = 0
        
        jobs = JobPosition.query.join(Company).filter(
            JobPosition.status == JobStatus.APPROVED,
            Company.approval_status == ApprovalStatus.APPROVED,
            Company.status == CompanyStatus.ACTIVE
        ).all()
        
        for job in jobs:
            if is_student_eligible(student,job):
                eligible_jobs += 1
                
        applications = Application.query.filter_by(student_id=student.id).count()
        shortlisted = Application.query.filter_by(student_id=student.id, status=ApplicationStatus.SHORTLISTED).count()
        interviews = Application.query.filter_by(student_id=student.id, status=ApplicationStatus.INTERVIEW).count()
        selected = Application.query.filter_by(student_id=student.id, status=ApplicationStatus.SELECTED).count()
        placements = Placement.query.filter_by(student_id=student.id).count()
        
        return {
            "student_name": student.student_name,
            "branch": student.branch,
            "cgpa": student.cgpa,
            "approved_jobs": approved_jobs,
            "eligible_jobs": eligible_jobs,
            "applications": applications,
            "shortlisted": shortlisted,
            "interviews": interviews,
            "selected": selected,
            "placements": placements
        }, 200
        
class ExportApplications(Resource):
    @student_required
    def post(self):
        from tasks.exports import export_application_history

        user = db.session.get(User, int(get_jwt_identity()))
        student = user.student
        
        export_application_history.delay(student.id)
        
        return {
            "message": "Your export has started. You will receive an email once it is completed!"
        }, 202
