from datetime import date, timedelta, datetime

from tasks.celery_app import celery
from tasks.context import app
from tasks.email_utils import send_email

from models import Application

@celery.task
def send_interview_reminders():
    with app.app_context():
        
        tomorrow = date.today() + timedelta(days=1)
        
        start = datetime.combine(tomorrow, datetime.min.time())
        end = datetime.combine(tomorrow, datetime.max.time())
        
        interviews = Application.query.filter(
            Application.interview_date >= start,
            Application.interview_date <= end
        ).all()
        
        count = 0
        
        for application in interviews:
            student = application.student
            company = application.job_position.company
            
            message = f"""
            
Hello {student.student_name},
            
This is a reminder that your interview is scheduled for tomorrow.

Company: {company.company_name}
Position: {application.job_position.job_title}
Interview Date: {application.interview_date}

Best Wishes,
Placement Portal
"""

            send_email(
                student.user.email,
                "Interview Reminder", 
                message
            )
            count += 1
            
    return f"{count} reminder(s) sent."
