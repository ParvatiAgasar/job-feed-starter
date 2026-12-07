# Job Feed Starter

A Python-based job feed application built as part of the Beep Engineering hiring task.

## Overview

This project processes 325 fictional job listings and provides a fresher-focused job feed with filtering and search functionality.

## Features

- Fixed the three failing tests without modifying the tests.
- Normalizes city names.
- Filters fresher-friendly job listings.
- Removes duplicate job entries.
- Provides a Flask-based search API.
- Supports filtering jobs by city and role.

## Tech Stack

- Python
- Flask
- Pytest

## Installation

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Run Tests

```bash
pytest -q
```

## Run the API

```bash
python app.py
```

## API Endpoint

`GET /jobs`

Supported query parameters:

- `city` – Filter jobs by city.
- `q` – Search jobs by role or title.

Example:

`GET /jobs?city=Pune&q=analyst`

## Project Structure

```text
job-feed-starter/
├── data/
├── jobfeed/
├── tests/
├── app.py
├── ISSUE.md
├── NOTES.md
├── README.md
└── requirements.txt
```

## Note

All job listings in this project are fictional and provided for the hiring task.