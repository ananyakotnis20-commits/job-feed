"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

# Alternate city names mapped to one standard name.
# Keys are lowercase, so whatever we look up must be lowercased too.
CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}


def load(path="data/jobs.json"):
    # FIX: encoding="utf-8" -- Windows defaults to another encoding,
    # which crashes on characters like "₹"
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _clean(s):
    """Lowercase and collapse whitespace: '  Data   Analyst ' -> 'data analyst'.
    str(s or "") turns None into "" so missing values don't crash."""
    # .split() with no argument splits on ANY whitespace and drops empties,
    # then " ".join puts exactly one space back between words.
    return " ".join(str(s or "").split()).lower()


def normalize_city(city):
    # FIX: clean first, THEN look up. Before, "Bangalore" never matched
    # the lowercase key "bangalore", so aliases were silently skipped.
    c = _clean(city)                       # " BANGALORE " turn to"bangalore"
    # If it's an alias, return the standard name; otherwise title-case it.
    return CITY_ALIASES.get(c, c.title())  # "bangalore" turn to "Bengaluru", "pune" turn to "Pune"


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    # FIX: so a missing/None experience doesn't crash .lower()
    e = str(experience or "").lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)           # "0-2 yrs" fixing to ["0", "2"]
    # FIX: nums[0] (first = lower bound), not nums[-1] (last = upper bound).
    # Before, "0-2 yrs" returned 2 and "1-3 years" returned 3, so freshers were dropped.
    return int(nums[0]) if nums else None 


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    # .get() instead of ["experience"] so a job missing the key doesn't crash.
    y = min_years(job.get("experience"))
    # None means we couldn't read the experience, so don't count it as fresher.
    return y is not None and y <= 1


def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []                  # seen = keys already kept; out = result in original order
    for j in jobs:
        # FIX: compare cleaned values, not raw strings. Before, "TCS"/"tcs" or
        # "Pune"/"pune " counted as different posts, so duplicates survived.
        # normalize_city also makes "Bangalore" and "Bengaluru" the same city.
        k = (_clean(j.get("company")), _clean(j.get("title")), normalize_city(j.get("city")))
        if k not in seen:                  
            seen.add(k)
            out.append(j)
    return out


def fresher_feed(jobs):
    # Pipeline: remove duplicates -> keep only fresher posts ->
    # return a COPY of each job with the cleaned city name (original data untouched).
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]