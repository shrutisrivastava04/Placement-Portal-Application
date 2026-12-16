from celery import Celery
from celery.schedules import crontab


celery = Celery(
    "placement-portal",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)

celery.conf.timezone = "Asia/Kolkata"

celery.conf.beat_schedule = {
    "daily-reminders": {
        "task": "tasks.reminders.send_interview_reminders",
        "schedule": 30.0,
    },
    
    "monthly-report": {
        "task": "tasks.reports.generate_monthly_report",
        "schedule": 45.0,
    }
}

celery.autodiscover_tasks(["tasks"])
