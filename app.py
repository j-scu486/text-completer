from fastapi import FastAPI, Query
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from services import Trie
import re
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

trie = Trie()

@app.on_event("startup")
async def startup_event():
    """Load dictionary when server starts"""
    with open("hunspell_US.txt") as file:
        for word in file:
            word = word.strip()
            if word:
                trie.insert(word)

class AutocompleteResponse(BaseModel):
    prefix: str
    suggestions: list[str]


@app.get("/completions")
def completion(text: str = Query(
    ...,
    min_length=1,
    max_length=50,
    pattern=r"^[a-zA-Z\s]+$",
    description="Search prefix (letters only)"
)):
    results = []

    if re.search(r'\s', text): # Whitespace exists -> sentence completion
        results = llm_completion(text, 5)
    else:
        results = trie.autocomplete(text)

    return AutocompleteResponse(prefix=text, suggestions=results)


class CompletionRequest(BaseModel):
    text: str
    completion: str


@app.post("/completions")
def record_completion(request: CompletionRequest):
    pass
