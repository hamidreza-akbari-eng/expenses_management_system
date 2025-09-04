from fastapi import APIRouter, Path, status
from fastapi.responses import JSONResponse

from expenses.models import expenses_database
from expenses.schemas import (
    ExpenseCreateSchema,
    ExpenseResponseSchema,
    ExpenseUpdateSchema,
)

router = APIRouter(tags=["Expenses"], prefix="/finance_system")


def id_generator():
    return (
        max(expense["id"] for expense in expenses_database) + 1
        if expenses_database
        else 1
    )


@router.get("/expenses", response_model=list[ExpenseResponseSchema])
async def retrieve_all_expenses():
    return JSONResponse(status_code=status.HTTP_200_OK, content=expenses_database)


@router.get("/expenses/{expense_id}", response_model=ExpenseResponseSchema)
async def retrive_specefic_expense(expense_id: int = Path()):
    for expense in expenses_database:
        if expense.get("id") == expense_id:
            return JSONResponse(status_code=status.HTTP_200_OK, content=expense)
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND, content="user not found."
    )


@router.post("/expenses", response_model=ExpenseResponseSchema)
async def create_expense(request: ExpenseCreateSchema):
    new_expense = {
        "id": id_generator(),
        "description": request.description,
        "amount": request.amount,
    }
    expenses_database.append(new_expense)
    return JSONResponse(status_code=status.HTTP_201_CREATED, content=new_expense)


@router.put("expenses/{expense_id}", response_model=ExpenseResponseSchema)
async def update_expense(request: ExpenseUpdateSchema, expense_id: int = Path()):
    for expense in expenses_database:
        if expense.get("id") == expense_id:
            expense.update(
                {
                    "id": expense["id"],
                    "description": request.description,
                    "amount": request.amount,
                }
            )
            return JSONResponse(status_code=status.HTTP_200_OK, content=expense)
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND, content="user not found."
    )


@router.delete("/expenses/{expense_id}", response_model=list[ExpenseResponseSchema])
async def delete_expense(expense_id: int = Path()):
    for expense in expenses_database:
        if expense.get("id") == expense_id:
            expenses_database.remove(expense)
            return JSONResponse(
                status_code=status.HTTP_202_ACCEPTED,
                content="expense deleted successfully.",
            )
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND, content="expense not found."
    )
