import pandas as pd
from Applications.log_writer import logger
from io import BytesIO
from typing import List
from Models.salary_dto import SalaryDTO
from Models.constants import TitleSalaryExcel as title

#Đọc file excel và chuyển đổi thành danh sách SalaryDTO
def read_excel(file_bytes: bytes) -> List[SalaryDTO]:
    excelData = pd.read_excel(BytesIO(file_bytes), engine='openpyxl',dtype={title.CCCD: str})

    salary_dtos = []
    for index, row in excelData.iterrows():
        salary_dto = SalaryDTO(
            employee_code=row[title.EMPLOYEE_CODE],
            employee_fullname=row[title.EMPLOYEE_FULLNAME],
            employee_position=row[title.EMPLOYEE_POSITION],
            employee_email=row[title.EMPLOYEE_EMAIL],
            entry_date=row[title.ENTRY_DATE],
            standard_labor=row[title.STANDARD_LABOR],
            actual_labor=row[title.ACTUAL_LABOR],
            actual_work_days=row[title.ACTUAL_WORK_DAYS],
            total_unpaid_leave_days=row[title.TOTAL_UNPAID_LEAVE_DAYS],
            actual_basic_salary=row[title.ACTUAL_BASIC_SALARY],
            actual_work_efficiency_score=row[title.ACTUAL_WORK_EFFICIENCY_SCORE],
            actual_allowance=row[title.ACTUAL_ALLOWANCE],
            standard_basic_salary=row[title.STANDARD_BASIC_SALARY],
            standard_work_efficiency_score=row[title.STANDARD_WORK_EFFICIENCY_SCORE],
            standard_allowance=row[title.STANDARD_ALLOWANCE],
            meal_support=row[title.MEAL_SUPPORT],
            parking_support=row[title.PARKING_SUPPORT],
            welfare=row[title.WELFARE],
            other_amounts=row[title.OTHER_AMOUNTS],
            total_salary=row[title.TOTAL_SALARY],
            bhxh_amount=row[title.BHXH_AMOUNT],
            tncn_tax=row[title.TNCN_TAX],
            total_deduction=row[title.TOTAL_DEDUCTION],
            advance_deduction=row[title.ADVANCE_DEDUCTION],
            net_back_pay=row[title.NET_BACK_PAY],
            other_recoveries=row[title.OTHER_RECOVERIES],
            net_salary=row[title.NET_SALARY],
            file_subject=row[title.FILE_SUBJECT],
            CCCD=row[title.CCCD],
            month= row[title.MONTH].month,  # Extract month from date
            year=row[title.MONTH].year  # Extract year from date
        )
        salary_dtos.append(salary_dto)
        
    return salary_dtos    
