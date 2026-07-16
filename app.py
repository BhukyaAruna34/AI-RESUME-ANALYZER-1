from flask import Flask, render_template, request
import os
import pdfplumber
from flask import send_file
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def home():

    resume_text = ""
    ats_score = 0
    matched_skills = []
    missing_skills = []

    if request.method == "POST":

        file = request.files["resume"]
        job_description = request.form["job_description"]

        if file and file.filename.endswith(".pdf"):

            filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
            file.save(filepath)

            with pdfplumber.open(filepath) as pdf:
                for page in pdf.pages:
                    text = page.extract_text()
                    if text:
                        resume_text += text + "\n"

            skills = [
                "python",
                "java",
                "sql",
                "html",
                "css",
                "javascript",
                "flask",
                "git",
                "github",
                "aws",
                "docker",
                "excel",
                "power bi",
                "devops"
            ]

            resume_lower = resume_text.lower()
            jd_lower = job_description.lower()

            for skill in skills:
                if skill in jd_lower:
                    if skill in resume_lower:
                        matched_skills.append(skill)
                    else:
                        missing_skills.append(skill)

            total_required = len(matched_skills) + len(missing_skills)

            if total_required > 0:
                ats_score = int((len(matched_skills) / total_required) * 100)

    return render_template(
    "index.html",
    resume_text=resume_text,
    ats_score=ats_score,
    matched_skills=matched_skills,
    missing_skills=missing_skills,
    suggestions="Add the missing skills to improve your ATS score." if missing_skills else "Excellent! Your resume matches all required skills."
)

if __name__ == "__main__":
    app.run(debug=True)