from datetime import datetime, timezone
from decimal import Decimal
from enum import Enum
from uuid import UUID, uuid4

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="FinTech Lab API", version="0.2.0")


class TransactionType(str, Enum):
    credit = "credit"
    debit = "debit"


class TransactionCreate(BaseModel):
    amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    type: TransactionType
    description: str = Field(min_length=1, max_length=200)
    category: str | None = None


class Transaction(TransactionCreate):
    id: UUID
    created_at: datetime


# "Banco de dados" temporário em memória (vira PostgreSQL na Semana 2)
transactions_db: list[Transaction] = []


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/transactions", response_model=Transaction, status_code=201)
def create_transaction(payload: TransactionCreate):
    transaction = Transaction(
        id=uuid4(),
        created_at=datetime.now(timezone.utc),
        **payload.model_dump(),
    )
    transactions_db.append(transaction)
    return transaction


@app.get("/transactions", response_model=list[Transaction])
def list_transactions():
    return transactions_db
