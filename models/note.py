from pydantic import BaseModel

class Note(BaseModel):
    noteTitle: str
    noteDesc: str
    important: bool