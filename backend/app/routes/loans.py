from fastapi import APIRouter, Header

from app.schemas import ForeclosureInitBody, ForeclosureInitOut
from app.services.foreclosure import initiate_foreclosure

router = APIRouter(prefix="/loans")


@router.post("/foreclosure/init", response_model=ForeclosureInitOut)
async def init_foreclosure(body: ForeclosureInitBody, x_user_id: str = Header(...)):
    return await initiate_foreclosure(x_user_id, body)
