
JOBS = {
    "Customer Service Representative": [
        "Customer Service",
        "Communication",
        "Problem Solving",
        "Cash Handling"
    ],

    "Cloud Support Specialist": [
        "Python",
        "Azure",
        "Cloud Computing",
        "Problem Solving"
    ],

    "Data Analyst": [
        "Python",
        "SQL",
        "Microsoft Excel",
        "Data Analysis"
    ],

    "Administrative Assistant": [
        "Microsoft Word",
        "Microsoft Excel",
        "Communication",
        "Time Management"
    ],

    "Project Coordinator": [
        "Project Management",
        "Leadership",
        "Teamwork",
        "Communication"
    ]
}


def match_jobs(found_skills):
    matches = []
    skill_set = set(found_skills)

    for job_title, required_skills in JOBS.items():
        matched_skills = [
            skill for skill in required_skills
            if skill in skill_set
        ]
        missing_skills = [
    skill for skill in required_skills
    if skill not in skill_set
]

        if matched_skills:
            match_percentage = round(
                len(matched_skills) / len(required_skills) * 100
            )

            
            matches.append({
                "job_title": job_title,
                "match_percentage": match_percentage,
                "matched_skills": matched_skills,
                "missing_skills": missing_skills
            })


    matches.sort(
        key=lambda job: job["match_percentage"],
        reverse=True
    )

    return matches
