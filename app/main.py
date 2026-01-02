from fastapi import FastAPI
from pydantic import BaseModel
from app.inference import generate_text

app = FastAPI(title="Custom GPT-SLM API")

class Request(BaseModel):
    prompt: str
    max_tokens: int = 200

@app.post("/generate")
def generate(req: Request):
    return {"response": generate_text(req.prompt, req.max_tokens)}
