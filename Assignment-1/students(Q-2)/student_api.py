"""Serve a small, synthetic student scores dataset on a local HTTP endpoint."""

from fastapi import FastAPI

app = FastAPI()

scores = [
    {"student": "Anjali", "score": 85},
    {"student": "Rahul", "score": 72},
    {"student": "Priya", "score": 94},
    {"student": "Kiran", "score": 70},
    {"student": "Sneha", "score": 91},
]

@app.get("/scores")
def get_scores():
    return scores
