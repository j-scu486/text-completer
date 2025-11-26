from fastapi import FastAPI, Query, HTTPException, status
from pydantic import BaseModel, Field
from fastapi.middleware.cors import CORSMiddleware
from services import Trie
import re
from llm import llm_completion
import db
import logging


app = FastAPI()
logger = logging.getLogger(__name__)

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
minimum_completions = 5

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


@app.get("/completions", response_model=AutocompleteResponse)
def completion(text: str = Query(
    ...,
    min_length=1,
    max_length=50,
    pattern=regex_validation,
    description="Search prefix (letters only)"
)):
    try:
        results = [row[0] for row in db.get_recent_completions(text)]

        completions = minimum_completions - len(results)

        if re.search(r'\s', text) and completions > 0: # Whitespace exists -> sentence completion
            results += llm_completion(text, completions)

            if len(results) < minimum_completions:
                raise HTTPException(status_code=500, detail="less than 5 completions")
        else:
            results += trie.autocomplete(text)[:minimum_completions]

        return AutocompleteResponse(prefix=text, suggestions=results)
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error in completion endpoint: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to generate completions"
        )


class CompletionRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=50, pattern=regex_validation)
    completion: str = Field(..., min_length=1, max_length=200)


@app.post("/completions", status_code=status.HTTP_201_CREATED)
def record_completion(request: CompletionRequest):
    try:
        lastrowid = db.insert_completion(request.text, request.completion)

        if lastrowid is None:
            logger.error(f"Failed to insert completion: {request.text}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to save completion"
            )

        return {
            "success": True,
            "id": lastrowid
        }

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error inserting completion: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to save completion"
        )

