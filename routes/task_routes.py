from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required

from database import db
from models.task import Task
from models.user import User
from models.audit_log import AuditLog
from flask_jwt_extended import get_jwt_identity # ✅ MOVED TO TOP
from datetime import datetime

task_bp = Blueprint("task", __name__)

# CREATE TASK
@task_bp.route("/tasks", methods=["POST"])
@jwt_required()
def create_task():
    data = request.json
    user_id = get_jwt_identity()

    task = Task(
        title=data["title"],
        description=data.get("description"),
        priority=data.get("priority"),
        status=data.get("status", "pending"),
        due_date=None,
        project_id=None
    )

    db.session.add(task)
    db.session.commit()

    # 🔹 AUDIT LOG
    log = AuditLog(
        action="CREATE",
        entity="Task",
        entity_id=task.id,
        user_id=user_id
    )
    db.session.add(log)
    db.session.commit()

    return jsonify({"message": "Task created", "task_id": task.id}), 201


# GET + FILTER TASKS
@task_bp.route("/tasks", methods=["GET"])
@jwt_required()
def get_tasks():
    status = request.args.get("status")
    priority = request.args.get("priority")
    due_date = request.args.get("due_date")
    assigned_to = request.args.get("assigned_to")

    query = Task.query

    if status:
        query = query.filter(Task.status == status)

    if priority:
        query = query.filter(Task.priority == priority)

    if due_date:
        query = query.filter(Task.due_date == due_date)

    if assigned_to:
        query = query.join(Task.assigned_users).filter(User.id == int(assigned_to))

    tasks = query.all()

    result = []
    for t in tasks:
        result.append({
            "id": t.id,
            "title": t.title,
            "status": t.status,
            "priority": t.priority,
            "due_date": str(t.due_date)
        })

    return jsonify(result)


# DELETE TASK
@task_bp.route("/tasks/<int:task_id>", methods=["DELETE"])
@jwt_required()
def delete_task(task_id):
    user_id = get_jwt_identity()
    task = Task.query.get_or_404(task_id)

# 🔹 AUDIT LOG
    log = AuditLog(
        action="DELETE",
        entity="Task",
        entity_id=task.id,
        user_id=user_id
    )
    db.session.add(log)
    db.session.delete(task)
    db.session.commit()

    return jsonify({"message": "Task deleted"})


# ASSIGN USER TO TASK
@task_bp.route("/tasks/<int:task_id>/assign", methods=["POST"])
@jwt_required()
def assign_user(task_id):
    data = request.json
    user_id = data.get("user_id")

    task = Task.query.get_or_404(task_id)
    user = User.query.get_or_404(user_id)

    task.assigned_users.append(user)
    db.session.commit()

    return jsonify({"message": "User assigned to task"})

@task_bp.route("/tasks/<int:task_id>", methods=["PUT"])
@jwt_required()
def update_task(task_id):
    data = request.json
    task = Task.query.get_or_404(task_id)

    if data.get("title"):
        task.title = data["title"]

    if data.get("status"):
        task.status = data["status"]

    if data.get("priority"):
        task.priority = data["priority"]

    if data.get("due_date"):
        task.due_date = datetime.strptime(data["due_date"], "%Y-%m-%d").date()

    db.session.commit()

    return jsonify({"message": "Task updated"})
