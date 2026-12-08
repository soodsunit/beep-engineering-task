"""HTTP interface for the job feed."""
from fastapi import FastAPI
from jobfeed.feed import load, search

app = FastAPI(title="Fresher Job Feed")

@app.get("/jobs")
def get_jobs(city: str | None = None, q: str | None = None, fresher_only: bool = True):
    return search(load(), city=city, role_contains=q, fresher_only=fresher_only)
