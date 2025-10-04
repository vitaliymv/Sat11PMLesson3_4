from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import courses
import users
from models import create_tables

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(users.router)
app.include_router(courses.router)

@app.on_event("startup")
def on_startup():
    create_tables()