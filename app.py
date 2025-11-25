from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from llm import llm_completion


app = FastAPI()

origins = [
    # add as necessary
    "http://localhost",
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/completions")
def completion(text: str):
    pass


class CompletionRequest(BaseModel):
    text: str
    completion: str


@app.post("/completions")
def record_completion(request: CompletionRequest):
    pass
