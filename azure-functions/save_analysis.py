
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
            SELECT ?, ?, ?
            WHERE NOT EXISTS (
                SELECT 1
                FROM dbo.ResumeAnalysis WITH (UPDLOCK, HOLDLOCK)
                WHERE blob_name = ?
            )
            """,
            blob_name,
            json.dumps(skills),
            json.dumps(matched_jobs),
            blob_name
        )

        conn.commit()

    finally:
        conn.close()