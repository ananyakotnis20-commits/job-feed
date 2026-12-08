Notes
min_years previously took the end of the years range (nums[-1]) so ‘0-2 yrs’ was taken as 2. Freshers were then filtered out. Now takes the start (nums[0]).
normalize_city checked synonyms, but never translated ‘Bangalore’ to ‘Bengaluru’ (always lower-cased).
dedupe analysed strings literally so ‘TCS’, ‘tcs’ and ‘Pune’, ‘pune ’ were not deduped.
Common functionality in _clean(): to lower-case and merge whitespace. Input safety. Windows: utf-8 encoding in load().
search() added which returns a list of jobs for a given city and/or job title. Results are de-duped and ordered by newest. Of 325 total, 231 were unique. Of these, 164 were for freshers.
Front-end
Python (build_feed.py) produces docs/feed.json based on the above test code. The web-page simply applies filters. There are no repeating front-end filters.
Discarded
JavaScript re-engineering of the fresher and city filters – versions would become inconsistent.
Un-actioned
The phrase ‘Up to 2 years’ was analysed as 2 (so not a fresher). feed.json needs to be re-built if jobs.json is altered. There are no tests for search().
Senior Software Engineer / 0-1 years