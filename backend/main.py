from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline

app = FastAPI()
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

class TextInput(BaseModel):
    text: str

@app.post("/summarize")
def summarize_text(data: TextInput):
    summary = summarizer(data.text, max_length=100, min_length=30, do_sample=False)
    return {"summary": summary[0]["summary_text"]}