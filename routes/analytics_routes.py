from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required
from datetime import date

from database import db
from models.task import Task
from models.audit_log import AuditLog

analytics_bp = Blueprint("analytics", __name__)

@analytics_bp.route("/analytics/summary", methods=["GET"])
@jwt_required()
def task_summary():
    total_tasks = Task.query.count()
    completed_tasks = Task.query.filter(Task.status == "completed").count()
    pending_tasks = Task.query.filter(Task.status == "pending").count()

    overdue_tasks = Task.query.filter(
        Task.due_date != None,
        Task.due_date < date.today(),
        Task.status != "completed"
    ).count()

    return jsonify({
        "total_tasks": total_tasks,
        "completed_tasks": completed_tasks,
        "pending_tasks": pending_tasks,
        "overdue_tasks": overdue_tasks
    })
@analytics_bp.route("/audit/logs", methods=["GET"])
@jwt_required()
def view_audit_logs():
    logs = AuditLog.query.order_by(AuditLog.timestamp.desc()).all()

    result = []
    for log in logs:
        result.append({
            "action": log.action,
            "entity": log.entity,
            "entity_id": log.entity_id,
            "user_id": log.user_id,
            "timestamp": str(log.timestamp)
        })

    return jsonify(result)
