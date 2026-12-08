"""HTTP API for the fresher job feed: GET /jobs?city=Pune&q=analyst"""
import os
from fastapi import FastAPI
from jobfeed.feed import load, search

app = FastAPI(title="Fresher Job Feed")

# Build an absolute path so it works no matter which folder the server starts in.
DATA = os.path.join(os.path.dirname(__file__), "data", "jobs.json")
JOBS = load(DATA)   # load once at startup, not on every request


@app.get("/")
def home():
    return {"try": "/jobs?city=Pune&q=analyst", "docs": "/docs"}


@app.get("/jobs")
def jobs(city: str | None = None, q: str | None = None, fresher_only: bool = True):
    # q maps to role_contains; all the cleaning and sorting lives in search()
    results = search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
    return {"count": len(results), "jobs": results}