from fastapi import FastAPI

from expenses.routes import router as expense_router

app = FastAPI()


app.include_router(expense_router)
