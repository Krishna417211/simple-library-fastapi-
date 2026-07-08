from fastapi import APIRouter, HTTPException

from ..data.books import fake_books_db

router = APIRouter(
    prefix="/books",
    tags=["books"],
    responses={404: {"description": "Not found"}},
)


@router.get("/")
async def read_books():
    return fake_books_db


@router.get("/{book_id}")
async def read_book(book_id: str):
    if book_id not in fake_books_db:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"book_id": book_id, **fake_books_db[book_id]}


@router.put(
    "/{book_id}",
    tags=["custom"],
    responses={403: {"description": "Operation forbidden"}},
)
async def update_book(book_id: str):
    if book_id != "dune":
        raise HTTPException(
            status_code=403, detail="You can only update the book: dune"
        )
    return {"book_id": book_id, "title": "Dune (Special Edition)"}
