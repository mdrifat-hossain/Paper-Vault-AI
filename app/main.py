from fastapi import FastAPI, status, Depends
from app.database import Base, engine, get_db
from app import models
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app import schemas
from app.routes import files_routes


app = FastAPI(
    title= "Paper Vault AI",
    description= "For paper Findings through external API"
)

Base.metadata.create_all(bind=engine)
app.include_router(files_routes.router)


@app.get("/")
def home():
    return{
        "message": "you are in home"
    }
    
    
@app.get("/health")
def health():
    return{
        "message": "All is perfect"
    }


