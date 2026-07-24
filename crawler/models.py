from pydantic import BaseModel


class Document(BaseModel):
    title: str
    url: str
    content: str


class Chunk(BaseModel):
    text: str
    source_url: str
    title: str
    chunk_id: int