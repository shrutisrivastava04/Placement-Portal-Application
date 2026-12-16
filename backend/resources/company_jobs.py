from flask import request
from flask_restful import Resource
from flask_jwt_extended import get_jwt_identity
from datetime import datetime

from models import db, User, JobPosition, JobType, WorkMode, ApprovalStatus, CompanyStatus
from utils.auth import company_required
from utils.cache import cache

class CreateJob(Resource):
    @company_required
    
    def post(self):
        user = db.session.get(User, int(get_jwt_identity()))
        company = user.company
        
        if company.approval_status != ApprovalStatus.APPROVED:
            return {
                "message" : "Company is not approved."
            }, 403
        
        if company.status != CompanyStatus.ACTIVE:
            return {
                "message" : "Company account is inactive."
            }, 403
        
        data = request.get_json()
        
        job = JobPosition(
            company_id=company.id,
            job_title=data.get('job_title'),
            job_description=data.get('job_description'),
            location=data.get('location'),
            work_mode=WorkMode(data.get('work_mode')),
            job_type=JobType(data.get('job_type')),
            salary=data.get("salary"),
            openings=data.get('openings'),
            min_cgpa=data.get("min_cgpa"),
            eligible_branches=data.get("eligible_branches"),
            passing_year=data.get('passing_year'),
            deadline=datetime.strptime(data.get('deadline'), "%Y-%m-%d").date(),
            skills_required=data.get("skills_required")
        )
        
        db.session.add(job)
        db.session.commit()
        cache.clear()
        
        return {
            "message": "Job created successfully! Waiting for approval by the admin!"
        }, 201
        
class CompanyJobs(Resource):
    @company_required
    
    def get(self):
        user = db.session.get(User, int(get_jwt_identity()))
        company = user.company
        jobs = JobPosition.query.filter_by(company_id=company.id).all()
        
        result = []
        
        for job in jobs:
            result.append({
                "id": job.id,
                "job_title": job.job_title,
                "location": job.location,
                "job_type": job.job_type.value,
                "salary" : job.salary,
                "work_mode": job.work_mode.value,
                "status": job.status.value,
                "openings": job.openings,
                "min_cgpa" : job.min_cgpa,
                "deadline": str(job.deadline)
            })
            
        return result, 200
    
class UpdateJob(Resource):
    @company_required
    
    def put(self, id):
        user = db.session.get(User, int(get_jwt_identity()))
        company = user.company
        
        job = db.session.get(JobPosition, id) 
        
        if job is None:
            return {
                "message" : "Job Not Found!"
            }, 404
        
        if job.company_id != company.id:
            return {"message": "Unauthorized!"}, 403
        
        data = request.get_json()
        
        job.job_title = data.get("job_title", job.job_title)
        job.job_description = data.get("job_description", job.job_description)
        job.location = data.get("location", job.location)
        job.salary = data.get("salary", job.salary)
        job.openings = data.get("openings", job.openings)
        job.min_cgpa = data.get("min_cgpa", job.min_cgpa)
        job.eligible_branches = data.get("eligible_branches", job.eligible_branches)
        job.skills_required = data.get("skills_required", job.skills_required)
        
        db.session.commit()
        cache.clear()
        
        return {
            "message": "Job updated successfully!"
        }, 200
        
class DeleteOwnJob(Resource):
    @company_required
    
    def delete(self, id):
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
            
        db.session.delete(job)
        db.session.commit()
        cache.clear()
        
        return {
            "message" : "Job deleted successfully!"
        }, 200
