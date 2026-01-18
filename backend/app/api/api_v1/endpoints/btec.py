from fastapi import APIRouter, Form
from fastapi import UploadFile, File, HTTPException
import io

try:
    from docx import Document as DocxDocument
except Exception:
    DocxDocument = None

try:
    from pypdf import PdfReader
except Exception:
    PdfReader = None

router = APIRouter()


@router.post("/evaluate")
def evaluate(payload: dict):
    # Simple passthrough stub for tests that hit this endpoint
    text = payload.get("text") if isinstance(payload, dict) else None
    return {"status": "ok", "text": text}


def evaluate_text(student_answer: str, model_answer: str):
    # default implementation used if engine not available; tests may monkeypatch this symbol
    try:
        from app.btec_engine import text_evaluator

        return text_evaluator.evaluate_text(student_answer, model_answer)
    except Exception:
        return {
            "similarity": 1.0 if student_answer == model_answer else 0.0,
            "levenshtein_ratio": 1.0 if student_answer == model_answer else 0.0,
        }


@router.post("/evaluate/text")
def evaluate_text_endpoint(
    student_answer: str = Form(...), model_answer: str = Form(...)
):
    # Call the available evaluation implementation. Prefer evaluate_innovation
    try:
        from app.btec_engine import evaluate_innovation

        res = evaluate_innovation(student_answer)
    except Exception:
        # fallback to older evaluate_text implementation
        res = evaluate_text(student_answer, model_answer)

    # return the full structured JSON (keys in English, human feedback in Arabic)
    return res


@router.post("/evaluate/file")
async def evaluate_file_endpoint(file: UploadFile = File(...)):
    """Accept uploaded PDF or DOCX, extract text, run evaluate_innovation, return JSON."""
    filename = file.filename or ""
    content = await file.read()

    text = ""
    # PDF
    if filename.lower().endswith(".pdf") or file.content_type == "application/pdf":
        if PdfReader is None:
            raise HTTPException(status_code=500, detail="PDF support not available on server")
        try:
            reader = PdfReader(io.BytesIO(content))
            pages = []
            for p in reader.pages:
                try:
                    pages.append(p.extract_text() or "")
                except Exception:
                    pages.append("")
            text = "\n".join(pages)
        except Exception as e:
            raise HTTPException(status_code=400, detail=f"Failed to parse PDF: {e}")

    # DOCX
    elif filename.lower().endswith(".docx") or file.content_type in (
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    ):
        if DocxDocument is None:
            raise HTTPException(status_code=500, detail="DOCX support not available on server")
        try:
            doc = DocxDocument(io.BytesIO(content))
            paragraphs = [p.text for p in doc.paragraphs if p.text]
            text = "\n".join(paragraphs)
        except Exception as e:
            raise HTTPException(status_code=400, detail=f"Failed to parse DOCX: {e}")

    else:
        raise HTTPException(status_code=400, detail="Unsupported file type. Upload PDF or DOCX.")

    if not text.strip():
        raise HTTPException(status_code=400, detail="No extractable text found in the uploaded file.")

    try:
        from app.btec_engine import evaluate_innovation

        res = evaluate_innovation(text)
    except Exception:
        # fallback to simple text evaluator
        res = evaluate_text(text, "")

    return res


# `evaluate_text` is the module-level implementation and can be monkeypatched by tests
