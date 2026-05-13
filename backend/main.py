from fastapi import FastAPI
from api.routes import router

app = FastAPI(title="AI Learning Agent")

app.include_router(router)

@app.get("/")
def root():
    return {"message": "AI Learning Agent Running"}