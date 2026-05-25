from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "hello"}

@app.get("/recommend/{user_id}")
def recommend(user_id: int):
    return {"user_id": user_id, "recommendations": ["item1", "item2"]}
@app.post("/feedback")
def feedback(data: dict):
    return {"received": data}

@app.get("/health")
def health():
    return {"status": "ok"}