from fastapi import FastAPI , HTTPException
from fastapi.responses import FileResponse, RedirectResponse
from pathlib import Path

from app import db
from app.schema import UrlIN , Url 

import secrets
import string
from contextlib import asynccontextmanager
from app import rag
from app.schema import Ask




@asynccontextmanager
async def lifespan(app: FastAPI):

    rag.build_index()


    yield


app = FastAPI(title="url shortner", lifespan=lifespan)


INDEX_HTML = Path(__file__).parent / "static" / "index.html"


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(INDEX_HTML)


def make_code():
    chars = string.ascii_letters + string.digits
    return "".join(secrets.choice(chars)for _ in range(6))


@app.post("/shorten" , response_model=Url , status_code=201)

def shorten(body: UrlIN):
    code = make_code()
    sql = db.run_query(
        "INSERT INTO url (original_url , short_url) VALUES (%s , %s)",
        (body.original_url, code),


    )
    row = db.run_query("SELECT * FROM url WHERE id = %s",
    (sql.lastrowid,)).rows[0]

    return row


@app.get("/{short_url}")
def get_shorten(short_url : str):
    rows = db.run_query(
        "SELECT original_url FROM url WHERE short_url =  %s", (short_url,)).rows

    if not rows : 
        raise HTTPException(
            status_code=404,
            detail="shorten url not found"

        )

    db.run_query("UPDATE url SET clicks = clicks +  1 WHERE short_url = %s", (short_url,))

    return RedirectResponse(rows[0]["original_url"])


@app.post("/ask")
def ask(body: Ask):
    return {"answer" : rag.answer(body.question)}

