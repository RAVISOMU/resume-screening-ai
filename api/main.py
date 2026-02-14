from fastapi import FastAPI, UploadFile, File
import shutil
import os

from core.parser import extract_text
from core.cleaner import clean_text
from core.embeddings import get_embedding
from core.matcher import match_score
from core.llm_explainer import explain
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/score")
async def score_resume(file: UploadFile = File(...), jd: str = ""):
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text(file_path)
    text = clean_text(text)

    resume_vec = get_embedding(text)
    jd_vec = get_embedding(jd)
    score = match_score(resume_vec, jd_vec)

    # synchronous call
    explanation = explain(text, jd)

    return {
        "score": float(score),
        "explanation": explanation
    }

