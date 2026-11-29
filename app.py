import time
from flask import Flask, render_template, request
from flask import redirect, url_for, session
from save_analysis import save_resume_analysis

import os
import json
from uuid import uuid4

from azure.identity import DefaultAzureCredential
from azure.storage.blob import BlobServiceClient
from azure.storage.queue import QueueClient, TextBase64EncodePolicy
from azure.core.exceptions import ResourceNotFoundError

app = Flask(__name__)

app.config.update(
    SESSION_COOKIE_SECURE=True,
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax"
)

app.secret_key = os.environ.get("FLASK_SECRET_KEY") or os.urandom(32)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

STORAGE_ACCOUNT_NAME = os.getenv(
    "STORAGE_ACCOUNT_NAME", "emeraldstoragewestus26"
)

STORAGE_CONTAINER_NAME = "resumes"

QUEUE_ACCOUNT_NAME = os.getenv(
    "QUEUE_ACCOUNT_NAME", "emeraldstoragewestus26"
)

RESULTS_ACCOUNT_NAME = os.getenv("RESULTS_ACCOUNT_NAME", "emeraldstoragewestus26")

credential = DefaultAzureCredential()

blob_service_client = BlobServiceClient(
    account_url=f"https://{STORAGE_ACCOUNT_NAME}.blob.core.windows.net",
    credential=credential
)

results_service_client = BlobServiceClient(
    account_url=f"https://{RESULTS_ACCOUNT_NAME}.blob.core.windows.net",
    credential=credential
)

queue_client = QueueClient(
    account_url=f"https://{QUEUE_ACCOUNT_NAME}.queue.core.windows.net",
    queue_name="resume-processing",
    credential=credential,
    message_encode_policy=TextBase64EncodePolicy()
)


@app.after_request
def add_security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["Strict-Transport-Security"] = "max-age=31536000"
    response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"
    response.headers["Cache-Control"] = "no-store"
    return response

@app.route("/health")
def health():
    from urllib.request import urlopen

    backend_url = os.getenv("BACKEND_HEALTH_URL")

    if not backend_url:
        return {"status": "unhealthy"}, 503

    try:
        with urlopen(backend_url, timeout=5) as response:
            if response.status == 200:
                return {"status": "healthy"}, 200
    except Exception:
        pass

    return {"status": "unhealthy"}, 503

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["GET", "POST"])
def upload():

    if request.method == "POST":

        file = request.files.get("resume")

        if not file or not file.filename:
            return "Please select a resume.", 400

        extension = os.path.splitext(file.filename)[1].lower()

        if extension not in (".pdf", ".docx"):
            return "Only PDF and DOCX files are allowed.", 400

        signature = file.stream.read(8)
        file.stream.seek(0)

        if extension == ".pdf" and not signature.startswith(b"%PDF-"):
            return "Invalid PDF file.", 400

        if extension == ".docx" and not signature.startswith(b"PK\x03\x04"):
            return "Invalid DOCX file.", 400

        blob_name = f"{uuid4().hex}{extension}"

        try:
            blob_client = blob_service_client.get_blob_client(
                container=STORAGE_CONTAINER_NAME,
                blob=blob_name
            )

            blob_client.upload_blob(
                file.stream,
                overwrite=False
            )

            queue_client.send_message(json.dumps({
                "blob_name": blob_name,
                "container_name": STORAGE_CONTAINER_NAME,
                "storage_account": STORAGE_ACCOUNT_NAME
            }))

            session["resume_id"] = blob_name
            session["submitted_at"] = time.time()
        except Exception:
            app.logger.exception("Resume submission failed")
            return "Unable to submit resume. Please try again.", 503

        return redirect(url_for("results", blob_name=blob_name))

    return render_template("upload.html")


@app.route("/results/<blob_name>")
def results(blob_name):

    if session.get("resume_id") != blob_name:
        return "Access denied.", 403

    result_blob = results_service_client.get_blob_client(
        container=STORAGE_CONTAINER_NAME,
        blob=f"results/{blob_name}.json"
    )

    try:
        result = json.loads(
            result_blob.download_blob().readall()
        )

    except ResourceNotFoundError:
        if time.time() - session.get("submitted_at", 0) > 180:
            return (
                "Processing is taking longer than expected. "
                "Please try uploading again later.",
                504
            )

        return render_template(
            "processing.html",
            blob_name=blob_name
        )

    except Exception:
        app.logger.exception("Result retrieval failed")
        return "Unable to retrieve results.", 503

    if result.get("status") == "failed":
        return render_template("error.html"), 422

    if result.get("status") != "completed":
        return render_template(
            "processing.html",
            blob_name=blob_name
        )

    return render_template(
        "results.html",
        skills=result["skills"],
        jobs=result["matched_jobs"]
    )


if __name__ == "__main__":
    app.run(debug=False)
