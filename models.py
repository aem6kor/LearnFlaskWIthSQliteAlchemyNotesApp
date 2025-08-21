from flask_sqlalchemy import SQLAlchemy

# Create db object (to be used in app.py)
db = SQLAlchemy()

# Note Model (represents a table in the DB)
class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)          # Unique ID
    title = db.Column(db.String(100), nullable=False)     # Note title
    content = db.Column(db.Text, nullable=False)          # Note content

    def __repr__(self):
        return f"<Note {self.title}>"
