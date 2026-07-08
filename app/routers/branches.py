from fastapi import APIRouter, HTTPException

from ..data.branches import fake_branches_db

router = APIRouter(
    prefix="/branches",
    tags=["branches"],
    responses={404: {"description": "Not found"}},
)


@router.get("/")
async def read_branches():
    return fake_branches_db


@router.get("/{branch_id}")
async def read_branch(branch_id: str):
    if branch_id not in fake_branches_db:
        raise HTTPException(status_code=404, detail="Branch not found")
    return {"branch_id": branch_id, **fake_branches_db[branch_id]}
