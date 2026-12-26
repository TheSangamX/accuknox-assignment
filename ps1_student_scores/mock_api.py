from fastapi import FastAPI

app = FastAPI()

STUDENTS = [
    {"name": "Aarav", "score": 95},
    {"name": "Diya", "score": 82},
    {"name": "Kabir", "score": 67},
    {"name": "Meera", "score": 74},
    {"name": "Rohan", "score": 40},
    {"name": "Sara", "score": 58},
]

@app.get("/scores")
def get_scores():
    return STUDENTS