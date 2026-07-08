from fastapi import APIRouter, HTTPException

from ..data.members import fake_members_db

router = APIRouter(
    prefix="/members",
    tags=["members"],
    responses={404: {"description": "Not found"}},
)


@router.get("/")
async def read_members():
    return fake_members_db


@router.get("/{member_id}")
async def read_member(member_id: str):
    if member_id not in fake_members_db:
        raise HTTPException(status_code=404, detail="Member not found")
    return {"member_id": member_id, **fake_members_db[member_id]}
