from fastapi import FastAPI
from .routers import employees
from .database import init_db

app = FastAPI()

@app.on_event("startup")
async def startup_event():
    init_db()

app.include_router(employees.router)