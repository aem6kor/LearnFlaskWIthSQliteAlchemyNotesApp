from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Note

app = Flask(__name__)

# Secret key for flash messages
app.config["SECRET_KEY"] = "supersecretkey"

# SQLite Database config
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///notes.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Initialize db with app
db.init_app(app)

# Create tables if not exists
with app.app_context():
    db.create_all()

# Home Page → List all notes
@app.route("/", methods=["GET"])
def index():
    sort = request.args.get("sort", "asc")  # asc or desc
    query = request.args.get("query", "")   # search text
    
    # Base query
    notes_query = Note.query
    
    # Apply search filter if query is present
    if query:
        notes_query = notes_query.filter(
            (Note.title.contains(query)) | (Note.content.contains(query))
        )
    
    # Apply sorting
    if sort == "desc":
        notes = notes_query.order_by(Note.title.desc()).all()
    else:
        notes = notes_query.order_by(Note.title.asc()).all()
    
    return render_template("index.html", notes=notes, sort=sort, query=query)


# Add Note (GET + POST)
@app.route("/add", methods=["GET", "POST"])
def add_note():
    if request.method == "POST":
        title = request.form["title"]
        content = request.form["content"]

        new_note = Note(title=title, content=content)
        db.session.add(new_note)     # INSERT
        db.session.commit()

        flash("Note added successfully!")
        return redirect(url_for("index"))

    return render_template("add_note.html")

# Delete Note
@app.route("/delete/<int:id>")
def delete(id):
    note = Note.query.get_or_404(id)   # SELECT * WHERE id=id
    db.session.delete(note)
    db.session.commit()
    flash("Note deleted!")
    return redirect(url_for("index"))

@app.route("/edit/<int:note_id>", methods=["GET", "POST"])
def edit_note(note_id):
    note = Note.query.get_or_404(note_id)

    if request.method == "POST":
        note.title = request.form["title"]
        note.content = request.form["content"]
        db.session.commit()
        flash("Note updated!")
        return redirect(url_for("index"))

    return render_template("edit_note.html", note=note)

@app.route("/search", methods=["GET", "POST"])
def search():
    query = ""
    results = []
    if request.method == "POST":
        query = request.form.get("query")
        if query:
            results = Note.query.filter(
                (Note.title.contains(query)) | (Note.content.contains(query))
            ).all()
    return render_template("search.html", query=query, results=results)


if __name__ == "__main__":
    app.run(debug=True)
