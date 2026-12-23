from uuid import uuid4

from fastapi import HTTPException

from app.models import Loan
from app.repositories.loans import find_user_loan
from app.schemas import ForeclosureInitBody, ForeclosureInitOut

FORECLOSURE_FEE_RATE = 0.02


async def initiate_foreclosure(
    user_id: str, body: ForeclosureInitBody
) -> ForeclosureInitOut:
    loan = await _load_active_loan(body.loan_account_id, user_id)
    fee = round(loan.outstanding_amount * FORECLOSURE_FEE_RATE, 2)
    return ForeclosureInitOut(
        request_id=str(uuid4()),
        loan_account_id=str(loan.id),
        outstanding_amount=loan.outstanding_amount,
        foreclosure_fee=fee,
        total_payable=loan.outstanding_amount + fee,
    )


async def _load_active_loan(loan_account_id, user_id: str) -> Loan:
    loan = await find_user_loan(loan_account_id, user_id)
    if loan is None:
        raise HTTPException(status_code=404, detail="Loan not found")
    if loan.status != "active":
        raise HTTPException(status_code=409, detail="Loan is not active")
    return loan
