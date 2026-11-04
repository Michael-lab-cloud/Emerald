
import re

SKILLS = [
    "Python",
    "Java",
    "JavaScript",
    "HTML",
    "CSS",
    "SQL",
    "Microsoft Excel",
    "Microsoft Word",
    "Azure",
    "AWS",
    "Cloud Computing",
    "Customer Service",
    "Communication",
    "Teamwork",
    "Leadership",
    "Problem Solving",
    "Project Management",
    "Data Analysis",
    "Time Management",
    "Cash Handling"
]


def analyze_skills(resume_text):
    found_skills = []

    for skill in SKILLS:
        pattern = r"\b" + re.escape(skill) + r"\b"

        if re.search(pattern, resume_text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills
