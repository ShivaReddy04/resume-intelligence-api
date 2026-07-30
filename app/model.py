from config import MODEL_NAME

def parse_resume(resume_text: str):
    return {
        "model": MODEL_NAME,
        "status": "success"
    }