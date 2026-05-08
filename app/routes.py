from flask import Blueprint, request, jsonify
from . import db
from .models import Todo

todos_bp = Blueprint("todos", __name__)


@todos_bp.route("/todos", methods=["GET"])
def get_todos():
    """
    Get all todos
    ---
    parameters:
      - name: completed
        in: query
        type: boolean
        required: false
      - name: priority
        in: query
        type: string
        enum: [low, medium, high]
        required: false
    responses:
      200:
        description: List of todos
    """
    query = Todo.query
    completed = request.args.get("completed")
    priority  = request.args.get("priority")

    if completed is not None:
        query = query.filter_by(completed=completed.lower() == "true")
    if priority:
        query = query.filter_by(priority=priority)

    todos = query.order_by(Todo.created_at.desc()).all()
    return jsonify([t.to_dict() for t in todos]), 200


@todos_bp.route("/todos/<int:todo_id>", methods=["GET"])
def get_todo(todo_id):
    """
    Get a single todo
    ---
    parameters:
      - name: todo_id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: A todo item
      404:
        description: Not found
    """
    todo = Todo.query.get_or_404(todo_id)
    return jsonify(todo.to_dict()), 200


@todos_bp.route("/todos", methods=["POST"])
def create_todo():
    """
    Create a new todo
    ---
    parameters:
      - in: body
        name: body
        schema:
          required:
            - title
          properties:
            title:
              type: string
            description:
              type: string
            priority:
              type: string
              enum: [low, medium, high]
    responses:
      201:
        description: Created
      400:
        description: Bad request
    """
    data = request.get_json()
    if not data or not data.get("title"):
        return jsonify({"error": "Title is required"}), 400

    todo = Todo(
        title=data["title"],
        description=data.get("description", ""),
        priority=data.get("priority", "medium")
    )
    db.session.add(todo)
    db.session.commit()
    return jsonify(todo.to_dict()), 201


@todos_bp.route("/todos/<int:todo_id>", methods=["PUT"])
def update_todo(todo_id):
    """
    Update a todo
    ---
    parameters:
      - name: todo_id
        in: path
        type: integer
        required: true
      - in: body
        name: body
        schema:
          properties:
            title:
              type: string
            description:
              type: string
            completed:
              type: boolean
            priority:
              type: string
              enum: [low, medium, high]
    responses:
      200:
        description: Updated
      404:
        description: Not found
    """
    todo = Todo.query.get_or_404(todo_id)
    data = request.get_json()

    if "title"       in data: todo.title       = data["title"]
    if "description" in data: todo.description = data["description"]
    if "completed"   in data: todo.completed   = data["completed"]
    if "priority"    in data: todo.priority    = data["priority"]

    db.session.commit()
    return jsonify(todo.to_dict()), 200


@todos_bp.route("/todos/<int:todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    """
    Delete a todo
    ---
    parameters:
      - name: todo_id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Deleted
      404:
        description: Not found
    """
    todo = Todo.query.get_or_404(todo_id)
    db.session.delete(todo)
    db.session.commit()
    return jsonify({"message": f"Todo {todo_id} deleted"}), 200


@todos_bp.route("/todos/stats", methods=["GET"])
def get_stats():
    """
    Get todo statistics
    ---
    responses:
      200:
        description: Stats summary
    """
    total     = Todo.query.count()
    completed = Todo.query.filter_by(completed=True).count()
    pending   = total - completed
    return jsonify({
        "total":     total,
        "completed": completed,
        "pending":   pending,
        "by_priority": {
            "high":   Todo.query.filter_by(priority="high").count(),
            "medium": Todo.query.filter_by(priority="medium").count(),
            "low":    Todo.query.filter_by(priority="low").count(),
        }
    }), 200
