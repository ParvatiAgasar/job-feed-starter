"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""

import json
import re

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai"
}


def load(path="data/jobs.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    c = city.strip().lower()
    return CITY_ALIASES.get(c, c.title())


def min_years(experience):
    """Smallest number of years a post accepts."""
    e = experience.lower()

    if "fresher" in e or "intern" in e:
        return 0

    nums = re.findall(r"\d+", e)
    return int(nums[0]) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1


def dedupe(jobs):
    """Remove duplicate posts using company, title and city."""
    seen = set()
    out = []

    for j in jobs:
        key = (
            j["company"].strip().lower(),
            j["title"].strip().lower(),
            normalize_city(j["city"]).lower()
        )

        if key not in seen:
            seen.add(key)
            out.append(j)

    return out


def fresher_feed(jobs):
    return [
        dict(j, city=normalize_city(j["city"]))
        for j in dedupe(jobs)
        if is_fresher(j)
    ]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Search jobs by city and role, optionally showing only fresher jobs."""

    results = [
        dict(j, city=normalize_city(j["city"]))
        for j in dedupe(jobs)
        if not fresher_only or is_fresher(j)
    ]

    if city:
        selected_city = normalize_city(city).lower()
        results = [
            j for j in results
            if j["city"].lower() == selected_city
        ]

    if role_contains:
        role = role_contains.strip().lower()
        results = [
            j for j in results
            if role in j["title"].lower()
        ]

    results.sort(key=lambda j: j.get("posted_on", ""), reverse=True)

    return results