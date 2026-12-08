# Work log: raw notes

Log



How the code works:

```mermaid

flowchart LR

A[data/jobs.json

325 posts] --> B[dedupe

cleaned company + title + city]

B -->|231 unique| C[is_fresher



min_years ≤ 1]



C -->|164 fresher| D[normalize_city

Bangalore → Bengaluru]

D --> E[search

city / role / newest first]

E --> F[build_feed.py

writes docs/feed.json]

F --> G[docs/index.html

city filter + search box]

G --> H[GitHub Pages

live site]

```

Three bugs found:

Function Input Before After Reason

min_years "0-2 yrs" 2 not fresher 0 fresher Function used nums[-1] (maximum number), rather than nums[0]

normalize_city Bangalore Bangalore Bengaluru Dictionary keys were in lowercase but input text was not converted to lower case

dedupe TCS & tcs 2 1 Direct string comparison used

Sanity test (check.py)

search(jobs, city="pune", role_contains="analyst") gives 1 output: Data Analyst, Pune, 0-2 yrs (2026-11-13).

search(jobs) gives 164 fresher jobs

search(jobs, fresher_only=False) gives 231 (deduped) jobs.

Initial issues (Windows)



1. Double-clicking on python launched Microsoft Store. Should have used either ‘py’ or venv python.

2. PowerShell prevented venv from activating. So execution policy was changed: Set-ExecutionPolicy -Scope CurrentUser RemoteSigned.

3. Zip file created sub-folder. Code executed from sub-folder: job-feed-starter/.

4. ModuleNotFoundError: jobfeed. Should have run: python -m pytest -q.

5. Git was not installed, so installed using winget.

6. Committed venv and __pycache__ folders. Added .gitignore and then removed these files: git rm --cached.

7. Website displayed root README. Changed website source to /docs/.

What was decided



Feed is generated using Python and filtering is done through JavaScript. This ensures there is one source for both the fresher and city criteria.

Text was escaped to prevent HTML injection from job details.

Experience was given more weight than title. Therefore, an output such as ‘Senior Software Engineer, 0-1 years’ continues to be displayed. This was recognised as an area for improvement.