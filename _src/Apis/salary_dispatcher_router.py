from fastapi import File, UploadFile, APIRouter
from Applications.excel_reader import read_excel

salary_dispatcher_router = APIRouter()

#Endpoint post handle notify salary
@salary_dispatcher_router.post("/send_salary_notification")
async def send_salary_notification(file: UploadFile = File(...)):
    content = await file.read()
    salary_dtos = await read_excel(content)
    print(salary_dtos)