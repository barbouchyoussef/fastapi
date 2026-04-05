from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

class Output(BaseModel):
    message: str

app = FastAPI()

@app.get("/")
def serve_html():
    return FileResponse("index.html")

@app.get("/api", response_model=Output)
def read_api():
    return Output(message="Hello, World!")