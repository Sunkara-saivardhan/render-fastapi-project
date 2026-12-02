# FastAPI Practice Projects

A collection of Python exercises for learning FastAPI endpoints and common API patterns.

## Problem

Practice routing, working with JSON, and exploring common backend integrations through small examples.

## Tech stack

Python, FastAPI, Uvicorn, Pydantic, Requests

## Features

The exercises cover basic routes, JSON-backed examples, authentication patterns, external requests, and uploads.

## Approach

Each script explores a distinct API technique. `main.py` includes basic endpoints such as `/` and `/about`.

## Run locally

Clone the repository and create a virtual environment.

```bash
git clone https://github.com/Sunkara-saivardhan/render-fastapi-project.git
cd render-fastapi-project
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Start from the repository root. Open `http://127.0.0.1:8000/docs` to explore the routes for `main.py`. Other modules are standalone exercises with their own setup. Use synthetic data for examples.

## Project structure

`main.py` contains the introductory API. `main2.py`, `main3.py`, and `main4.py` contain additional exercises. `authentication.py`, `dependency_auth.py`, and `oauth2.py` cover authentication examples. `external_api.py` and `fileupload.py` contain integration examples.

## Screenshot

<!-- Add a screenshot in docs/ or assets/ and link it here. -->

_Swagger UI with sample routes to be added._
