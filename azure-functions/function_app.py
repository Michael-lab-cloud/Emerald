import os
import logging
import json
import azure.functions as func

from datetime import datetime, timezone
from azure.identity import ManagedIdentityCredential
from azure.storage.blob import BlobServiceClient

from resume_processor import extract_resume_text
from skills_analyzer import analyze_skills
from job_matcher import match_jobs

app = func.FunctionApp()

credential = ManagedIdentityCredential(
    client_id=os.environ["AZURE_CLIENT_ID"]
)

blob_service = BlobServiceClient(
    account_url=f"https://{os.environ['STORAGE_ACCOUNT_NAME']}.blob.core.windows.net",
    credential=credential
)


@app.queue_trigger(
    arg_name="msg",
    queue_name="resume-processing",
    connection="AzureWebJobsStorage"
)
def ProcessResume(msg: func.QueueMessage) -> None:

    data = json.loads(msg.get_body().decode("utf-8"))

    storage_account = data["storage_account"]
    container_name = data["container_name"]
    blob_name = data["blob_name"]

    if storage_account not in (
        "emeraldstoragewestus26",
        "emeraldstoragenorway26"
    ):
        raise ValueError("Unauthorized storage account")

    if container_name != "resumes":
        raise ValueError("Unauthorized container")

    source_service = BlobServiceClient(
        account_url=f"https://{storage_account}.blob.core.windows.net",
        credential=credential
    )

    source_blob = source_service.get_blob_client(
        container=container_name,
        blob=blob_name
    )

    file_bytes = source_blob.download_blob().readall()

    resume_text = extract_resume_text(file_bytes, blob_name)

    if not resume_text:
        raise ValueError("No readable resume text")

    found_skills = analyze_skills(resume_text)
    matched_jobs = match_jobs(found_skills)

    try:
        from save_analysis import save_resume_analysis

        save_resume_analysis(
            blob_name,
            found_skills,
            matched_jobs
        )

    except Exception as error:
        error_blob = blob_service.get_blob_client(
            container="resumes",
            blob=f"errors/{blob_name}.json"
        )

        error_blob.upload_blob(
            json.dumps({
                "error_type": type(error).__name__,
                "error": str(error)
            }),
            overwrite=True
        )

        raise

    logging.info("SQL_SAVE_SUCCESS: %s", msg.id)

    result = {
        "status": "completed",
        "processed_at": datetime.now(timezone.utc).isoformat(),
        "resume": data,
        "skills": found_skills,
        "matched_jobs": matched_jobs
    }

    result_blob = blob_service.get_blob_client(
        container="resumes",
        blob=f"results/{blob_name}.json"
    )

    result_blob.upload_blob(
        json.dumps(result, indent=2),
        overwrite=True
    )

    logging.info("RESUME_ANALYSIS_COMPLETED: %s", msg.id)

@app.route(route="health", methods=["GET"],
           auth_level=func.AuthLevel.ANONYMOUS)
def health(req: func.HttpRequest) -> func.HttpResponse:
    return func.HttpResponse(
        json.dumps({"status": "healthy"}),
        status_code=200,
        mimetype="application/json"
    )

@app.timer_trigger(
    schedule="0 0 3 * * *",
    arg_name="timer",
    run_on_startup=False,
    use_monitor=True
)
def CleanupExpiredResumes(timer: func.TimerRequest) -> None:
    if os.getenv("ENABLE_SQL_CLEANUP", "false").lower() != "true":
        return

    from database import get_db_connection

    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("EXEC dbo.CleanupExpiredResumes")
        deleted = cursor.fetchone()[0]
        conn.commit()
        logging.info("SQL_CLEANUP_SUCCESS: %s records deleted", deleted)
    finally:
        conn.close()



@app.queue_trigger(
    arg_name="msg",
    queue_name="resume-processing-poison",
    connection="AzureWebJobsStorage"
)
def HandleFailedResume(msg: func.QueueMessage) -> None:
    data = json.loads(msg.get_body().decode("utf-8"))

    blob_name = data["blob_name"]

    import re

    if not re.fullmatch(r"[a-f0-9]{32}\.(pdf|docx)", blob_name):
        logging.warning("Invalid failed resume identifier")
        return

    if data.get("storage_account") != os.environ["STORAGE_ACCOUNT_NAME"]:
        return

    if data.get("container_name") != "resumes":
        return

    result_blob = blob_service.get_blob_client(
        container="resumes",
        blob=f"results/{blob_name}.json"
    )

    if result_blob.exists():
        return

    result_blob.upload_blob(
        json.dumps({
            "status": "failed",
            "message": "Unable to process your resume. Please try another document."
        }),
        overwrite=False
    )

    logging.warning("RESUME_PROCESSING_FAILED: %s", msg.id)
