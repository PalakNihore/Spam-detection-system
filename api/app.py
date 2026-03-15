from fastapi import FastAPI
from schemas.call_schema import CallData
from services.spam_detector import predict_spam

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Spam Call Detection API"}

@app.post("/detect-spam")
def detect_spam(call: CallData):

    result = predict_spam(call.dict())

    return {
        "caller_number": call.caller_number,
        "spam_prediction": result["prediction"],
        "spam_probability": result["spam_probability"]
    }