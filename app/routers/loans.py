from fastapi import APIRouter, HTTPException

from ..data.loans import fake_loans_db

router = APIRouter(
    prefix="/loans",
    tags=["loans"],
    responses={404: {"description": "Not found"}},
)


@router.get("/")
async def read_loans():
    return fake_loans_db


@router.get("/{loan_id}")
async def read_loan(loan_id: str):
    if loan_id not in fake_loans_db:
        raise HTTPException(status_code=404, detail="Loan not found")
    return {"loan_id": loan_id, **fake_loans_db[loan_id]}


@router.put(
    "/{loan_id}/return",
    tags=["custom"],
    responses={403: {"description": "Operation forbidden"}},
)
async def return_loan(loan_id: str):
    if loan_id not in fake_loans_db:
        raise HTTPException(status_code=404, detail="Loan not found")
    fake_loans_db[loan_id]["returned"] = True
    return {"loan_id": loan_id, "returned": True}
