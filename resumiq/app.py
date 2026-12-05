# app.py - Flask server. Routes connect web addresses to pages.
import os, uuid
from flask import Flask, render_template, request
from analyzer.extract import extract_text
from analyzer.analyze import analyze as run_analysis

BASE = os.path.dirname(os.path.abspath(__file__))
UPLOAD_DIR = os.path.join(BASE, "uploads")
ALLOWED = {"pdf", "docx"}

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024      # 5 MB limit

@app.route("/")
def landing():
    return render_template("landing.html")

@app.route("/analyze", methods=["GET", "POST"])
def analyze():
    if request.method == "GET":
        return render_template("upload.html")

    file = request.files.get("resume")
    job_desc = request.form.get("job_description", "")
    if not file or file.filename == "":
        return render_template("upload.html", error="Please choose a resume file."), 400
    ext = file.filename.rsplit(".", 1)[-1].lower() if "." in file.filename else ""
    if ext not in ALLOWED:
        return render_template("upload.html", error="Only PDF and DOCX files are allowed."), 400

    path = os.path.join(UPLOAD_DIR, uuid.uuid4().hex + "." + ext)   # random name = safe
    file.save(path)
    try:
        text = extract_text(path, ext)
    except Exception:
        return render_template("upload.html", error="This file could not be read. It may be damaged or password protected."), 400
    finally:
        if os.path.exists(path):
            os.remove(path)                                        # delete after reading

    if len(text.strip()) < 50:
        return render_template("upload.html", error="No readable text found. Scanned or image-only PDFs are not supported yet."), 400

    result = run_analysis(text, job_desc)
    return render_template("result.html", r=result, filename=file.filename)

@app.errorhandler(413)
def too_big(e):
    return render_template("upload.html", error="File is too large. Maximum size is 5 MB."), 413

if __name__ == "__main__":
    app.run(debug=True)
