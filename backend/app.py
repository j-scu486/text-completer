from fastapi import FastAPI, Query, HTTPException
from pydantic import BaseModel, Field
from fastapi.middleware.cors import CORSMiddleware
from services import Trie
import re
from llm import llm_completion
import db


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
regex_validation = r"^[a-zA-Z\s.,!?;:'\"()-]+$"

@app.on_event("startup")
async def startup():
    """Load dictionary when server starts"""
    with open("hunspell_US.txt") as file:
        for word in file:
            word = word.strip()
            if word:
                trie.insert(word)

    """Initialize Database"""
    db.init_db()

class AutocompleteResponse(BaseModel):
    prefix: str
    suggestions: list[str]


@app.get("/completions")
def completion(text: str = Query(
    ...,
    min_length=1,
    max_length=50,
    pattern=regex_validation,
    description="Search prefix (letters only)"
)):
    results = [row[0] for row in db.get_recent_completions(text)]

    completions = 5 - len(results)

    if re.search(r'\s', text) and completions > 0: # Whitespace exists -> sentence completion
        results += llm_completion(text, completions)

        if len(results) < 5:
            raise HTTPException(status_code=500, detail="less than 5 completions")
    else:
        results += trie.autocomplete(text)

    return AutocompleteResponse(prefix=text, suggestions=results)


class CompletionRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=50, pattern=regex_validation)
    completion: str


@app.post("/completions")
def record_completion(request: CompletionRequest):
    lastrowid = db.insert_completion(request.text, request.completion)

    if lastrowid is None:
        raise HTTPException(status_code=500, detail="could not insert completion")

    return {"success": 200}
