
from flask import Flask, render_template, request
from resume_scanner import extract_resume_text
from skills_analyzer import analyze_skills
from job_matcher import match_jobs

app = Flask(__name__)
@app.route('/health')
def health():
    return {'status': 'healthy'}, 200

app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/upload", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        file = request.files.get("resume")

        if not file or not file.filename:
            return "Please select a resume.", 400

        if not file.filename.lower().endswith((".pdf", ".docx")):
            return "Only PDF and DOCX files are allowed.", 400

        try:
            resume_text = extract_resume_text(file)
        except Exception:
            return "Unable to read this resume file.", 400

        if not resume_text:
            return "No readable text was found in the resume.", 400

       
       
        
        found_skills = analyze_skills(resume_text)

        matched_jobs = match_jobs(found_skills)

        return render_template(
            "results.html",
            skills=found_skills,
            jobs=matched_jobs
        )




    return render_template("upload.html")

if __name__ == "__main__":
    app.run(debug=True)
