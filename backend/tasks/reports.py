from flask import render_template
from tasks.celery_app import celery
from tasks.context import app
from tasks.email_utils import send_email

from models import Placement, User, UserRole

@celery.task
def generate_monthly_report():
    with app.app_context():
        
        admin = User.query.filter_by(role=UserRole.ADMIN).first()
        placements = Placement.query.all()
        
        html = render_template(
            "monthly_report.html",
            placements=placements,
            total=len(placements)
        )
        
        send_email(
            admin.email,
            "Monthly Placement Report", 
            html,
            content="html"
        )
        
        return "Monthly Report Sent"
        
