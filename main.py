from pathlib import Path

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from document_processor import extract_text
from rag import split_text, build_vector_index, search_similar_chunks
from llm import generate_answer


app = FastAPI(
    title="AI-Powered RAG Document Assistant"
)


FRONTEND_DIR = Path(__file__).parent


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


UPLOAD_DIR = Path("backend/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return FileResponse(FRONTEND_DIR / "index.html")


@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="No file selected."
        )

    extension = Path(file.filename).suffix.lower()

    if extension not in [".pdf", ".txt"]:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are supported."
        )

    file_path = UPLOAD_DIR / file.filename

    content = await file.read()

    file_path.write_bytes(content)

    try:
        text = extract_text(str(file_path))

        if not text.strip():
            raise HTTPException(
                status_code=400,
                detail="No readable text was found in the document."
            )

        document_chunks = split_text(text)

        number_of_chunks = build_vector_index(document_chunks)

        return {
            "message": "Document uploaded and processed successfully.",
            "filename": file.filename,
            "characters": len(text),
            "chunks": number_of_chunks
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


@app.post("/ask")
def ask_question(request: QuestionRequest):

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    results = search_similar_chunks(
        question,
        top_k=4
    )

    if not results:
        raise HTTPException(
            status_code=400,
            detail="Please upload a document first."
        )

    context = "\n\n".join(
        result["text"]
        for result in results
    )

    try:
        answer = generate_answer(
            question,
            context
        )

        return {
            "question": question,
            "answer": answer,
            "sources": results
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"LLM error: {str(e)}"
        )


app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")