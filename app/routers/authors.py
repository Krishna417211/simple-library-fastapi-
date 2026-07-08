from fastapi import APIRouter, HTTPException

from ..data.authors import fake_authors_db

router = APIRouter(
    prefix="/authors",
    tags=["authors"],
    responses={404: {"description": "Not found"}},
)


@router.get("/")
async def read_authors():
    return fake_authors_db


@router.get("/{author_id}")
async def read_author(author_id: str):
    if author_id not in fake_authors_db:
        raise HTTPException(status_code=404, detail="Author not found")
    return {"author_id": author_id, **fake_authors_db[author_id]}
