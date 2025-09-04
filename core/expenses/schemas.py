from pydantic import BaseModel, Field


class ExpenseCreateSchema(BaseModel):
    description: str = Field(..., description="description of the expense")
    amount: float = Field(..., description="expense cost amount")


class ExpenseResponseSchema(BaseModel):
    id: int = Field(..., description="the id of expense")
    description: str = Field(..., description="description of the expense")
    amount: float = Field(..., description="expense cost amount")


class ExpenseUpdateSchema(BaseModel):
    description: str = Field(..., description="description of the expense")
    amount: float = Field(..., description="expense cost amount")
