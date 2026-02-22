from database import db
from datetime import datetime
from models.user import User   # ✅ THIS WAS MISSING

task_user = db.Table(
    "task_user",
    db.Column("task_id", db.Integer, db.ForeignKey("task.id")),
    db.Column("user_id", db.Integer, db.ForeignKey("user.id"))
)

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)

    priority = db.Column(db.String(20))
    status = db.Column(db.String(20), default="pending")

    due_date = db.Column(db.Date)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    project_id = db.Column(db.Integer, db.ForeignKey("project.id"))

    assigned_users = db.relationship(
        "User",
        secondary=task_user,
        backref="tasks"
    )
