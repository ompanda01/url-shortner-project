# URL Shortener

A small URL shortener built with **FastAPI** and **MySQL 8.4** (in Docker).
Send a long URL and get a 6-character code back. Opening `/<code>` redirects to the original URL and counts the click.

## Tech stack

- Python, FastAPI, Uvicorn
- MySQL 8.4 (Docker), `mysql-connector-python` with a connection pool
- `pydantic-settings` for config from `.env`, `loguru` for logs

## Project structure

```
url-shortner-project/
├── app/
│   ├── main.py        # FastAPI app and routes
│   ├── db.py          # MySQL connection pool and run_query()
│   ├── schema.py      # Pydantic models (UrlIN, Url)
│   └── settings.py    # settings loaded from .env
├── docker-compose.yml # MySQL container
├── init.sql           # table + sample data (runs on first DB start)
├── requirements.txt
├── .env               # local config (not committed)
├── DATABASE.md        # database setup, schema and commands
└── README.md
```

## Setup

### 1. Clone and create a virtual environment

```bash
git clone https://github.com/ompanda01/url-shortner-project.git
cd url-shortner-project

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Create `.env`

```env
DB_HOST=127.0.0.1
DB_PORT=3310
DB_USER=url_shortner
DB_PASSWORD=your_password_here
DB_NAME=url_shortner
DB_POOL_SIZE=5
```

### 3. Start the database

```bash
docker compose up -d
```

See [DATABASE.md](DATABASE.md) for more database commands.

### 4. Run the app

```bash
uvicorn app.main:app --reload
```

The app runs at http://127.0.0.1:8000 and the API docs (Swagger) are at http://127.0.0.1:8000/docs.

## API

| Method | Path           | What it does                                            |
|--------|----------------|---------------------------------------------------------|
| POST   | `/shorten`     | Creates a short code for a URL (201)                    |
| GET    | `/{short_url}` | Redirects to the original URL and adds 1 to `clicks` (404 if the code is not found) |

### Create a short URL

```bash
curl -X POST http://127.0.0.1:8000/shorten \
  -H "Content-Type: application/json" \
  -d '{"original_url": "https://www.google.com"}'
```

Response:

```json
{
  "original_url": "https://www.google.com",
  "id": 3,
  "short_url": "aB3xZ9",
  "clicks": 0,
  "created": "2026-12-20T10:00:00"
}
```

### Open a short URL

```bash
curl -i http://127.0.0.1:8000/aB3xZ9
```

Or open http://127.0.0.1:8000/aB3xZ9 in a browser. The sample codes `google1` and `github1` work out of the box.

## Git workflow

```bash
git checkout shortner          # work on the shortner branch
git add .
git commit -m "message"
git push

# bring the latest main into shortner
git checkout main && git pull
git checkout shortner && git merge main && git push


```
Made by me while learning FastAPI.
