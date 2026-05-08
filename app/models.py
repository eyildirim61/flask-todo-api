from . import db
from datetime import datetime

class Todo(db.Model):
    id         = db.Column(db.Integer, primary_key=True)
    title      = db.Column(db.String(120), nullable=False)
    description= db.Column(db.String(500), default="")
    completed  = db.Column(db.Boolean, default=False)
    priority   = db.Column(db.String(10), default="medium")  # low / medium / high
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id":          self.id,
            "title":       self.title,
            "description": self.description,
            "completed":   self.completed,
            "priority":    self.priority,
            "created_at":  self.created_at.isoformat()
        }
