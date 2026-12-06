
from flask import Flask, render_template, request, flash, redirect, url_for
import uuid
import os
import shutil
from werkzeug.utils import secure_filename
from dotenv import load_dotenv

load_dotenv()

UPLOAD_FOLDER = "user_uploads"
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.secret_key = os.getenv("FLASK_SECRET_KEY", "development-secret-key")

# Ensure the upload directory exists.
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def allowed_file(filename):   # veifying for the user uploaded is what we need
    """Check whether the uploaded file has an allowed extension."""
    return ( "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS )


@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.route("/create", methods=["GET", "POST"])
def create():

    # Generate an ID for the upload form.
    myid = str(uuid.uuid4())

    if request.method == "POST":

        # Validate the submitted UUID before using it in a path.
        try:
            rec_id = str(uuid.UUID(request.form.get("myid", "")))
        except (ValueError, AttributeError):
            flash("Invalid upload session. Please try again.")
            return redirect(url_for("create"))

        desc = request.form.get("text", "").strip()

        # Collect files that actually contain filenames.
        uploaded_files = [
            file for file in request.files.values()
            if file and file.filename
        ]

        if not desc:
            flash("Please enter narration text.")
            return redirect(url_for("create"))

        if not uploaded_files:
            flash("Please upload at least one image.")
            return redirect(url_for("create"))

        # Validate every file before saving anything.
        filenames = []

        for file in uploaded_files:
            filename = secure_filename(file.filename)
            if not filename or not allowed_file(filename):     # Checking that user upload files is the allowed files or not
                flash("Only PNG, JPG and JPEG images are allowed.")
                return redirect(url_for("create"))

            if filename in filenames:                    # Checking whether the user uploaded any duplicated files
                flash("Duplicate filenames are not allowed in one upload.")
                return redirect(url_for("create"))

            filenames.append(filename)             # Save them for saving

        upload_dir = os.path.join(app.config["UPLOAD_FOLDER"], rec_id)

        # Avoid overwriting an existing upload session.
        if os.path.exists(upload_dir):
            flash("This upload session has already been used. Please try again.")
            return redirect(url_for("create"))

        os.makedirs(upload_dir)

        try:
            # Save uploaded images.
            for file, filename in zip(uploaded_files, filenames):
                file.save(os.path.join(upload_dir, filename))

            # Save narration text.
            with open(os.path.join(upload_dir, "desc.txt"), "w", encoding="utf-8") as f:
                f.write(desc)

            # Create the FFmpeg concat input file.
            with open(os.path.join(upload_dir, "input.txt"), "w", encoding="utf-8") as f:
                for filename in filenames:
                    f.write(f"file '{filename}'\n")
                    f.write("duration 1\n")

            # Tell the background worker that this upload is ready :- he worker will only process folders containing _ready.
            with open(os.path.join(upload_dir, "_ready"), "w") as f:
                f.write("ready")

        except Exception:
            # Remove an incomplete upload if saving fails.
            shutil.rmtree(upload_dir, ignore_errors=True)
            raise

        flash("Your images and narration have been uploaded successfully.")
        return redirect(url_for("create"))

    return render_template("create.html", myid=myid)


@app.route("/gallery")
def gallery():
    reels = [filename for filename in os.listdir("static/reels") if filename.lower().endswith(".mp4")]
    return render_template("gallery.html", reels=reels)


if __name__ == "__main__":
    app.run(debug=True)
