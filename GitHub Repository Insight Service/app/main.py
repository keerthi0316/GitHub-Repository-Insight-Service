from fastapi import FastAPI
from app.api.routes import router
from app.core.database import init_db

app = FastAPI(title="GitHub Repository Insight Service")

@app.on_event("startup")
async def startup():
    await init_db()

@app.get("/")
def root():
    return {
        "message": "GitHub Repository Insight Service is running",
        "docs": "/docs"
    }


app.include_router(router)
