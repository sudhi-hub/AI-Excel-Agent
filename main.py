from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
import shutil

from excel_analyzer import inspect_workbook
from agent import analyze_excel


# --------------------------------------------------
# CREATE FASTAPI APP
# --------------------------------------------------

app = FastAPI(
    title="Universal Excel AI Agent",
    version="1.0.0"
)


# --------------------------------------------------
# CORS
# --------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------------------------
# UPLOAD FOLDER
# --------------------------------------------------

UPLOAD_FOLDER = "../uploads"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)


# --------------------------------------------------
# REQUEST MODEL FOR ASK
# --------------------------------------------------

class AskRequest(BaseModel):
    question: str


# --------------------------------------------------
# HOME
# --------------------------------------------------

@app.get("/")
def home():
    return {
        "message": "Universal Excel AI Agent is running"
    }


# --------------------------------------------------
# UPLOAD EXCEL
# --------------------------------------------------

@app.post("/upload")
async def upload_excel(
    file: UploadFile = File(...)
):

    try:

        # Check file type
        if not file.filename.lower().endswith(
            (".xlsx", ".xlsm", ".xltx", ".xltm")
        ):
            return {
                "error": "Please upload a valid Excel file."
            }

        # Create file path
        file_path = os.path.join(
            UPLOAD_FOLDER,
            file.filename
        )

        # Save uploaded file
        with open(file_path, "wb") as buffer:

            shutil.copyfileobj(
                file.file,
                buffer
            )

        # Inspect workbook
        workbook_info = inspect_workbook(
            file_path
        )

        return {
            "message": "Excel uploaded successfully",
            "file_name": file.filename,
            "workbook": workbook_info
        }

    except Exception as e:

        return {
            "error": str(e)
        }


# --------------------------------------------------
# ASK EXCEL AI AGENT
# --------------------------------------------------

@app.post("/ask")
async def ask_question(
    request: AskRequest
):

    try:

        question = request.question.strip()

        # Check question
        if not question:

            return {
                "answer": "Please enter a question.",
                "data": []
            }

        # Find Excel files
        excel_files = []

        for filename in os.listdir(UPLOAD_FOLDER):

            if filename.lower().endswith(
                (".xlsx", ".xlsm", ".xltx", ".xltm")
            ):

                excel_files.append(
                    os.path.join(
                        UPLOAD_FOLDER,
                        filename
                    )
                )

        # No Excel file uploaded
        if not excel_files:

            return {
                "answer": "Please upload an Excel file first.",
                "data": []
            }

        # Get latest uploaded Excel file
        latest_file = max(
            excel_files,
            key=os.path.getmtime
        )

        # Analyze Excel using AI agent
        result = analyze_excel(
            latest_file,
            question
        )

        # Return result
        return result

    except Exception as e:

        return {
            "answer": f"Error analyzing Excel file: {str(e)}",
            "data": []
        }
    