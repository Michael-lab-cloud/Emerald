
import json
from database import get_db_connection


def save_resume_analysis(blob_name, skills, matched_jobs):
    conn = get_db_connection()

    try:
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO dbo.ResumeAnalysis
                (blob_name, skills, matched_jobs)
            VALUES (?, ?, ?)
            """,
            blob_name,
            json.dumps(skills),
            json.dumps(matched_jobs)
        )

        conn.commit()
        print("Resume analysis saved to Azure SQL!")

    finally:
        conn.close()
