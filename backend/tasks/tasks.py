import csv

from tasks.celery_app import celery
from tasks.context import app
from tasks.email_utils import send_email

from models import db, Application, Student

@celery.task
def export_application_history(user_id):
    with app.app_context():
        
        applications = Application.query.filter_by(
            student_id=user_id
        ).all()
        
        student = db.session.get(Student, user_id)
        
        filename = f"student_{user_id}_applications.csv"
        
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            
            writer.writerow([
                "Company", "Job", "Status", "Interview Date"
            ])
            
            for a in applications:
                
                writer.writerow([
                    a.job_position.company.company_name,
                    a.job_position.job_title,
                    a.status.value,
                    str (a.interview_date) if a.interview_date else ""
                ])
        
        send_email (
            student.user.email, "Application History Export",
            "Hi, \n\nYour application history has been exported successfully.\nPlease find the CSV attached.",
            attachment=filename
        )
        return filename
