from fastapi import FastAPI
from Models.constants import APP_TITLE, APP_DESCRIPTION, APP_VERSION
from Apis.salary_dispatcher_router import salary_dispatcher_router

app = FastAPI(
    title=APP_TITLE,
    description=APP_DESCRIPTION,
    version=APP_VERSION
)

app.include_router(salary_dispatcher_router, prefix="/api", tags=["Salary Dispatcher"])