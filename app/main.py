from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Resume Intelligence API")

class ResumeRequest(BaseModel):
    resume_text: str

@app.post("/parse")
def parse_resume(request: ResumeRequest):
    try:
        # Input validation
        if not request.resume_text.strip():
            return {"error": "Resume text cannot be empty"}

        # Dummy response (replace with actual model inference later)
        return {
            "message": "Resume parsed successfully",
            "model": "Qwen2.5-3B-Instruct",
            "data": {
                "name": "John Doe",
                "skills": ["Python", "FastAPI", "SQL"]
            }
        }

    except Exception as e:
        return {
            "error": str(e)
        }