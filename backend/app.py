from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_restful import Api
from werkzeug.security import generate_password_hash

from config import Config
from models import db, User, UserRole
from utils.cache import cache

from resources.auth import Login
from resources.profile import Profile, UpdateStudentProfile
from resources.student import StudentRegister
from resources.student_jobs import AvailableJobs, SearchJobs, ApplyJob, MyApplications, PlacementConfirmation, StudentDashboard, ExportApplications

from resources.company import (CompanyRegister, CompanyDashboard, ViewApplicants, CloseCompanyJob,
                            ShortlistApplicant, RejectApplicant, SelectApplicant, ScheduleInterview,
                            ViewStudentProfile)

from resources.company_jobs import CreateJob, CompanyJobs, UpdateJob, DeleteOwnJob

from resources.admin import (AdminDashboard, CompanyList, StudentList, JobList, ApplicationList,   
                            ApproveCompany, BlacklistCompany, DeactivateCompany, DeleteCompany, SearchCompanies,
                            BlacklistStudent, DeactivateStudent, SearchStudents,
                            ApproveJob, CloseJob, DeleteJob, StudentProfile)

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
cache.init_app(app)
jwt = JWTManager(app)

api = Api(app)

api.add_resource(Login, "/api/login")
api.add_resource(StudentRegister, "/api/register/student")
api.add_resource(CompanyRegister, "/api/register/company")
api.add_resource(Profile, "/api/profile")
api.add_resource(UpdateStudentProfile, "/api/student/profile")

api.add_resource(AdminDashboard, "/api/admin/dashboard")
api.add_resource(CompanyList, "/api/admin/companies")
api.add_resource(StudentList, "/api/admin/students")
api.add_resource(JobList, "/api/admin/jobs")
api.add_resource(ApplicationList, "/api/admin/applications")

api.add_resource(ApproveCompany, "/api/admin/company/<int:id>/approve")
api.add_resource(BlacklistCompany, "/api/admin/company/<int:id>/blacklist")
api.add_resource(DeactivateCompany, "/api/admin/company/<int:id>/deactivate")
api.add_resource(DeleteCompany, "/api/admin/company/<int:id>")

api.add_resource(BlacklistStudent, "/api/admin/student/<int:id>/blacklist")
api.add_resource(DeactivateStudent, "/api/admin/student/<int:id>/deactivate")
api.add_resource(StudentProfile, "/api/admin/student/<int:id>")
api.add_resource(ApproveJob, "/api/admin/job/<int:id>/approve")
api.add_resource(CloseJob, "/api/admin/job/<int:id>/close")
api.add_resource(DeleteJob, "/api/admin/job/<int:id>")

api.add_resource(SearchStudents, "/api/admin/students/search")
api.add_resource(SearchCompanies, "/api/admin/companies/search")

api.add_resource(CreateJob, "/api/company/job")
api.add_resource(CompanyJobs, "/api/company/jobs")
api.add_resource(UpdateJob, "/api/company/job/<int:id>")
api.add_resource(DeleteOwnJob, "/api/company/job/<int:id>")

api.add_resource(AvailableJobs, "/api/jobs")
api.add_resource(SearchJobs, "/api/jobs/search")
api.add_resource(ApplyJob, "/api/jobs/<int:id>/apply")
api.add_resource(MyApplications, "/api/student/applications")
api.add_resource(PlacementConfirmation, "/api/student/placements")
api.add_resource(StudentDashboard, "/api/student/dashboard")

api.add_resource(CompanyDashboard, "/api/company/dashboard")
api.add_resource(ViewApplicants, "/api/company/job/<int:id>/applicants")
api.add_resource(ShortlistApplicant, "/api/company/application/<int:application_id>/shortlist")
api.add_resource(RejectApplicant, "/api/company/application/<int:application_id>/reject")
api.add_resource(SelectApplicant, "/api/company/application/<int:application_id>/select")
api.add_resource(ScheduleInterview, "/api/company/application/<int:application_id>/interview")
api.add_resource(CloseCompanyJob, "/api/company/<int:id>/close")
api.add_resource(ViewStudentProfile, "/api/company/student/<int:student_id>")

api.add_resource(ExportApplications, "/api/student/export")
CORS(app)

def create_admin():
    admin = User.query.filter_by(role=UserRole.ADMIN).first()
    
    if admin is None:
        admin = User(username="admin", email="admin@ppa.com", password=generate_password_hash("admin123"), role=UserRole.ADMIN) 
        db.session.add(admin)
        db.session.commit()
        
if __name__ == "__main__":
    
    with app.app_context():
        db.create_all()
        create_admin()
        
    app.run(debug=app.config['DEBUG'])
