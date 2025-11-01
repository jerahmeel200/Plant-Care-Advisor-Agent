from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "🌱 Plant Care Advisor AI Agent is running!"}
