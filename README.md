# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.

## Backend solution
Requires Python 3.10+. From the repository root:

```sh
python -m pip install -r requirements.txt -r requirements-dev.txt
pytest -q
python -m uvicorn jobfeed.api:app --host 0.0.0.0 --port 8000
```

Open http://localhost:8000/docs or http://localhost:8000/jobs?city=Pune&q=analyst.
Optional `fresher_only=false` includes experienced roles. City aliases and title substring matching are case-insensitive. Results are JSON arrays sorted by ISO posting date descending; search keeps the newest matching duplicate. The original dedupe function retains the first occurrence. Data is fictional and read from the bundled JSON file.

For hosting, use `python -m pip install -r requirements.txt` as build command and `python -m uvicorn jobfeed.api:app --host 0.0.0.0 --port $PORT` as start command. No hosted deployment has been verified.
