from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, EmailStr

class ChatResponse(BaseModel):
    output: str

class MessageOut(BaseModel):
    id: str
    role: str
    content: str
    created_at: datetime

class DocumentOut(BaseModel):
    id: str
    original_name: str
    status: str
    page_count: int | None = None
    chunk_count: int | None = None
    error: str | None = None
    created_at: datetime


class SignupBody(BaseModel):
    name: str
    email: EmailStr
    password: str
    
class LoginBody(BaseModel):
    email: EmailStr
    password: str


class ForeclosureInitBody(BaseModel):
    loan_account_id: UUID


class ForeclosureInitOut(BaseModel):
    request_id: str
    loan_account_id: str
    outstanding_amount: float
    foreclosure_fee: float
    total_payable: float
