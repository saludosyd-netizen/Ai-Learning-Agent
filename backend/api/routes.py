from fastapi import APIRouter, UploadFile, File
from agents.document_agent import process_document
from agents.reasoning_agent import answer_question
from agents.planning_agent import generate_study_plan

router = APIRouter()

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    content = await file.read()
    result = process_document(file.filename, content)
    return result

@router.post("/ask")
async def ask_question(question: str):
    result = answer_question(question)
    return {"answer": result}

@router.post("/plan")
async def create_plan(course: str, exam_date: str):
    result = generate_study_plan(course, exam_date)
    return result