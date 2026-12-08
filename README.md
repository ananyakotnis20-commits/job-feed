# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.
## How to run
- Tests: `python -m pytest -q`
- Rebuild page data after changing jobs.json: `python build_feed.py`
- Live page: https://ananyakotnis20-commits.github.io/job-feed/

- API (live): https://job-feed-r0zt.onrender.com/jobs?city=Pune&q=analyst
- API docs: https://job-feed-r0zt.onrender.com/docs
- Run API locally: `uvicorn app:app --reload`