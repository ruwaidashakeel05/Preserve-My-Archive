import os
from datetime import date
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from urllib.parse import urlparse
from werkzeug.utils import secure_filename

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads")
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp"}

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{os.path.join(BASE_DIR, 'archive.db')}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 8 * 1024 * 1024  # 8 MB
app.secret_key = "dev-key-change-me"

db = SQLAlchemy(app)


class Memory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    place_name = db.Column(db.String(120), nullable=False)
    location = db.Column(db.String(120))
    note = db.Column(db.Text, nullable=False)
    memory_date = db.Column(db.String(20))
    image_filename = db.Column(db.String(200))
    visibility = db.Column(db.String(20), default="public")
    created_at = db.Column(db.DateTime, server_default=db.func.now())


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def build_image_url(image_source):
    if not image_source:
        return None
    parsed = urlparse(image_source)
    if parsed.scheme and parsed.netloc:
        return image_source
    return f"/static/uploads/{image_source}"


os.makedirs(UPLOAD_FOLDER, exist_ok=True)

with app.app_context():
    db.create_all()


@app.route("/")
def index():
    query = request.args.get("q", "").strip()
    memories_query = Memory.query.order_by(Memory.created_at.desc())
    if query:
        memories_query = memories_query.filter(
            Memory.place_name.ilike(f"%{query}%")
        )
    memories = memories_query.all()
    memories_with_images = []
    for memory in memories:
        memories_with_images.append(
            {
                "memory": memory,
                "image_url": build_image_url(memory.image_filename),
            }
        )
    return render_template("index.html", memories=memories_with_images, query=query)


@app.route("/upload", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        place_name = request.form.get("place_name", "").strip()
        location = request.form.get("location", "").strip()
        note = request.form.get("note", "").strip()
        memory_date = request.form.get("memory_date", "").strip()
        visibility = request.form.get("visibility", "public")
        file = request.files.get("image")

        if not place_name or not note:
            flash("A place name and a memory note are required.")
            return redirect(url_for("upload"))

        filename = None
        if file and file.filename:
            if not allowed_file(file.filename):
                flash("That image type is not supported. Use png, jpg, jpeg, gif, or webp.")
                return redirect(url_for("upload"))
            safe_name = secure_filename(file.filename)
            filename = f"{date.today().isoformat()}_{safe_name}"
            file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

        entry = Memory(
            place_name=place_name,
            location=location,
            note=note,
            memory_date=memory_date,
            image_filename=filename,
            visibility=visibility,
        )
        db.session.add(entry)
        db.session.commit()
        flash("Memory saved to the archive.")
        return redirect(url_for("detail", memory_id=entry.id))

    return render_template("upload.html")


@app.route("/memory/<int:memory_id>")
def detail(memory_id):
    memory = Memory.query.get_or_404(memory_id)
    return render_template(
        "detail.html",
        memory=memory,
        image_url=build_image_url(memory.image_filename),
    )


@app.route("/memory/<int:memory_id>/delete", methods=["POST"])
def delete(memory_id):
    memory = Memory.query.get_or_404(memory_id)
    if memory.image_filename and not memory.image_filename.startswith("http"):
        image_path = os.path.join(app.config["UPLOAD_FOLDER"], memory.image_filename)
        if os.path.exists(image_path):
            os.remove(image_path)
    db.session.delete(memory)
    db.session.commit()
    flash("Memory removed from the archive.")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
