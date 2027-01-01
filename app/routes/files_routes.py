from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas

router = APIRouter(
    prefix="/paper-manage",
    tags=["Papers"]
)


@router.post("/store-papers", status_code=status.HTTP_201_CREATED)
def store_papers(papers: schemas.PaperStore, db:Session = Depends(get_db)):
    
    new_paper = models.ResearchPaperList(**papers.model_dump())
    
    db.add(new_paper)
    db.commit()
    db.refresh(new_paper)
    
    
    return new_paper


@router.post("/find-papers", status_code=status.HTTP_201_CREATED)
def store_papers(papers: schemas.PaperStore, db:Session = Depends(get_db)):
    
    new_paper = models.ResearchPaperList(**papers.model_dump())
    
    db.add(new_paper)
    db.commit()
    db.refresh(new_paper)
    
    
    return new_paper


@router.get("/all-papers", status_code=status.HTTP_200_OK, response_model=list[schemas.PaperStore])
def get_allpaper(db: Session = Depends(get_db)):
    
    return db.query(models.ResearchPaperList).all()