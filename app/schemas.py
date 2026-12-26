from pydantic import BaseModel

class PaperStore(BaseModel):
    title: str
    rating: float
