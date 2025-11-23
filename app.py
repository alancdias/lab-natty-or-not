from flask import Flask, render_template, request, redirect, url_for, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tasks.db'
db = SQLAlchemy(app)
migrate = Migrate(app, db)

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    status = db.Column(db.String(20), default="nao-iniciada")
    notes = db.Column(db.Text, default="")

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "notes": self.notes
        }

@app.route("/")
def index():
    tasks = Task.query.all()
    tasks_dict = [t.to_dict() for t in tasks]
    return render_template("index.html", tasks=tasks_dict)

@app.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title")
    new_task = Task(title=title)
    db.session.add(new_task)
    db.session.commit()
    return redirect(url_for("index"))

@app.route("/update/<int:id>", methods=["POST"])
def update_task(id):
    task = Task.query.get_or_404(id)
    task.status = request.json.get("status")
    db.session.commit()
    return jsonify({"success": True})

@app.route("/edit/<int:id>", methods=["POST"])
def edit_task(id):
    task = Task.query.get_or_404(id)
    task.title = request.json.get("title")
    task.notes = request.json.get("notes")
    db.session.commit()
    return jsonify({"success": True})

@app.route("/delete/<int:id>", methods=["POST"])
def delete_task(id):
    task = Task.query.get_or_404(id)
    db.session.delete(task)
    db.session.commit()
    return jsonify({"success": True})

if __name__ == "__main__":
    app.run(debug=True)