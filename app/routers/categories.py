from fastapi import APIRouter, HTTPException

from ..data.categories import fake_categories_db

router = APIRouter(
    prefix="/categories",
    tags=["categories"],
    responses={404: {"description": "Not found"}},
)


@router.get("/")
async def read_categories():
    return fake_categories_db


@router.get("/{category_id}")
async def read_category(category_id: str):
    if category_id not in fake_categories_db:
        raise HTTPException(status_code=404, detail="Category not found")
    return {"category_id": category_id, **fake_categories_db[category_id]}
