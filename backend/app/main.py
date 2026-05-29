from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .schema import QueryRequest
from .model import generate_question

app = FastAPI()

# Frontend connect karne ke liye CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # later localhost:3000 bhi use kar sakte ho
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/generate")
def get_question(request: QueryRequest):

    # model.py function call
    question = generate_question(request.context)

    return {
        "question": question
    }