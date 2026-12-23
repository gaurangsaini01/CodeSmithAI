from uuid import UUID

from beanie import PydanticObjectId

from app.models import Loan


async def find_user_loan(loan_account_id: UUID, user_id: str) -> Loan | None:
    return await Loan.find_one(
        Loan.id == loan_account_id, Loan.user_id == PydanticObjectId(user_id)
    )
