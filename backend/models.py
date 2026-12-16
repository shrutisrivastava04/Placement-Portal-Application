from flask_sqlalchemy import SQLAlchemy
from enum import Enum
from datetime import datetime

db = SQLAlchemy()

class UserRole(Enum):
    ADMIN = "admin"
    COMPANY = "company"
    STUDENT = "student" 
    
class StudentStatus(Enum):
    ACTIVE="Active"
    BLACKLISTED="Blacklisted"
    DEACTIVATED="Deactivated"
    
class CompanyStatus(Enum):
    ACTIVE="Active"
    BLACKLISTED="Blacklisted"
    DEACTIVATED="Deactivated"
    
class ApprovalStatus(Enum):
    PENDING = "Pending"
    APPROVED = "Approved"
    REJECTED = "Rejected"
    
class JobStatus(Enum):
    PENDING = "Pending"
    APPROVED = "Approved"
    CLOSED = "Closed"

class JobType(Enum):
    FULL_TIME = "Full-Time"
    PART_TIME = "Part-Time"
    INTERNSHIP = "Internship"

class WorkMode(Enum):
    REMOTE = "Remote"
    ONSITE = "On-site"
    HYBRID = "Hybrid"
    
class ApplicationStatus(Enum):
    APPLIED = "Applied"
    SHORTLISTED = "Shortlisted"
    SELECTED = "Selected"
    REJECTED = "Rejected"
    INTERVIEW = "Interview"
    

class User(db.Model):
    
    __tablename__ = "users"
    
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True, nullable=False)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False) 
    role = db.Column(db.Enum(UserRole), nullable=False) 
    
    student = db.relationship("Student", back_populates='user', uselist=False, cascade='all, delete-orphan')
    company = db.relationship("Company", back_populates='user', uselist=False, cascade='all, delete-orphan')

class Student(db.Model):
    
    __tablename__ = 'students'
    
    id = db.Column(db.Integer, primary_key=True)
    student_name = db.Column(db.String(100), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), unique=True, nullable=False) 
    roll_no = db.Column(db.String(30), unique=True, nullable=False) 
    branch = db.Column(db.String(100), nullable=False)
    contact = db.Column(db.String(15), nullable=False)
    status = db.Column(db.Enum(StudentStatus), default=StudentStatus.ACTIVE, nullable=False)
    bio = db.Column(db.Text)
    cgpa = db.Column(db.Float, nullable=False)
    skills = db.Column(db.Text)
    gender = db.Column(db.String(20))
    age = db.Column(db.Integer)
    resume = db.Column(db.String(256))
    passing_year = db.Column(db.Integer, nullable=False)
    
    user = db.relationship("User", back_populates="student")
    applications = db.relationship("Application", back_populates='student', cascade='all, delete-orphan')
    placements = db.relationship("Placement", back_populates="student", cascade="all, delete-orphan")
    
class Company(db.Model):
    
    __tablename__ = 'companies'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), unique=True, nullable=False)
    company_name = db.Column(db.String(150), nullable=False)
    industry = db.Column(db.String(100))
    location = db.Column(db.String(200))
    description = db.Column(db.Text)
    approval_status = db.Column(db.Enum(ApprovalStatus), default=ApprovalStatus.PENDING, nullable=False)
    status = db.Column(db.Enum(CompanyStatus), default=CompanyStatus.ACTIVE, nullable=False)
    
    user = db.relationship("User", back_populates='company')
    job_positions = db.relationship("JobPosition", back_populates="company", cascade="all, delete-orphan")
    placements = db.relationship("Placement", back_populates='company')
    
class JobPosition(db.Model):
    
    __tablename__ = "job_positions"
    
    id = db.Column(db.Integer, primary_key=True)
    company_id = db.Column(db.Integer, db.ForeignKey("companies.id"), nullable=False) 
    job_title = db.Column(db.String(150), nullable=False)
    job_description = db.Column(db.Text)
    location = db.Column(db.String(100))
    work_mode = db.Column(db.Enum(WorkMode), nullable=False)
    job_type = db.Column(db.Enum(JobType), nullable=False)
    salary = db.Column(db.Float)
    openings = db.Column(db.Integer, nullable=False)
    min_cgpa = db.Column(db.Float)
    eligible_branches = db.Column(db.Text)
    passing_year = db.Column(db.Integer, nullable=False)
    deadline = db.Column(db.Date, nullable=False)
    skills_required = db.Column(db.Text)
    status = db.Column(db.Enum(JobStatus), default=JobStatus.PENDING, nullable=False)  
    
    company = db.relationship("Company", back_populates="job_positions")
    applications = db.relationship("Application", back_populates="job_position", cascade='all, delete-orphan')
    placements = db.relationship("Placement", back_populates="job_position")
    
class Application(db.Model):
    
    __tablename__ = "applications"
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("students.id"), nullable=False)
    job_position_id = db.Column(db.Integer, db.ForeignKey("job_positions.id"), nullable=False)
    application_date = db.Column(db.DateTime, default=datetime.utcnow)
    interview_date = db.Column(db.DateTime, nullable=True)
    status = db.Column(db.Enum(ApplicationStatus), default=ApplicationStatus.APPLIED, nullable=False)
    feedback = db.Column(db.Text)
    
    student = db.relationship("Student", back_populates='applications')
    job_position = db.relationship("JobPosition", back_populates="applications")
    
    __table_args__ = (db.UniqueConstraint("student_id", "job_position_id", name="unique_application"),)

class Placement(db.Model):
    
    __tablename__ = "placements"
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("students.id"), nullable=False)
    company_id = db.Column(db.Integer, db.ForeignKey("companies.id"), nullable=False)
    job_position_id = db.Column(db.Integer, db.ForeignKey("job_positions.id"))
    salary = db.Column(db.Float)
    joining_date = db.Column(db.Date)
    placed_on = db.Column(db.DateTime, default=datetime.utcnow)
    
    student = db.relationship("Student", back_populates='placements')
    company = db.relationship("Company", back_populates = "placements")
    job_position = db.relationship("JobPosition", back_populates="placements")
