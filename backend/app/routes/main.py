import sys
from pathlib import Path

import fitz
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware

BASE_DIR = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE_DIR))

from ai_engine.career_recommender import recommend_careers
from app.schemas import CareerRequest
from app.database.database import create_table, save_analysis
from app.database.database import get_connection

app = FastAPI(
    title="CareerMind AI",
    description="AI Career Guidance and Resume Analyzer",
    version="1.0.0"
)

@app.on_event("startup")
def startup_event():
    create_table()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "Welcome to CareerMind AI!"}


@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/careers/recommend")
def career_recommend(request: CareerRequest):
    if not request.skills:
        raise HTTPException(status_code=400, detail="Please provide skills.")

    recommendations = recommend_careers(request.skills)

    save_analysis(
        input_type="manual",
        skills=request.skills,
        recommendations=recommendations
    )

    return {"recommendations": recommendations}

@app.post("/resume/analyze")
async def analyze_resume(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")

    content = await file.read()

    try:
        document = fitz.open(stream=content, filetype="pdf")
        resume_text = " ".join(page.get_text() for page in document)
        document.close()
    except Exception:
        raise HTTPException(status_code=400, detail="Could not read PDF.")

    if not resume_text.strip():
        raise HTTPException(status_code=400, detail="No readable text found.")

    available_skills = [
        "python", "java", "javascript", "html", "css",
        "sql", "excel", "pandas", "numpy", "machine learning",
        "deep learning", "tensorflow", "scikit-learn",
        "fastapi", "django", "react", "selenium", "postman",
        "manual testing", "automation testing", "power bi",
        "statistics", "git", "bootstrap", "mysql",
        "postgresql", "rest api"
    ]

    extracted_skills = [
        skill for skill in available_skills
        if skill in resume_text.lower()
    ]

    recommendations = recommend_careers(extracted_skills)

    save_analysis(
        input_type="resume",
        filename=file.filename,
        skills=extracted_skills,
        recommendations=recommendations
    )

    return {
        "filename": file.filename,
        "extracted_skills": extracted_skills,
        "recommendations": recommendations
    }

@app.get("/history")
def get_analysis_history():
    connection = get_connection()

    rows = connection.execute("""
        SELECT * FROM analysis_history
        ORDER BY created_at DESC
    """).fetchall()

    connection.close()

    import json

    history = []

    for row in rows:
        history.append({
            "id": row["id"],
            "input_type": row["input_type"],
            "filename": row["filename"],
            "skills": json.loads(row["skills"]),
            "recommendations": json.loads(row["recommendations"]),
            "created_at": row["created_at"]
        })

    return {"history": history}
