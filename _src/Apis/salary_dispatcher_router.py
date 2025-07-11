from fastapi import File, UploadFile, APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from Applications.excel_reader import read_excel
from Applications.payslip_generator import PayslipGenerator
from Applications.email_sender import send_mail_and_write_excel_status
from io import BytesIO

salary_dispatcher_router = APIRouter()

#Endpoint post handle notify salary
@salary_dispatcher_router.post("/send_salary_notification")
async def send_salary_notification(mailuser:str, mailpass:str,file: UploadFile = File(...)):
    try:
        # Read Excel file
        content = await file.read()
        salary_dtos = read_excel(content)
        
        if not salary_dtos:
            raise HTTPException(status_code=400, detail="No salary data found in Excel file")
        print(f"✅ Successfully read {len(salary_dtos)} salary records from Excel")
        
        # Generate payslips
        payslip_generator = PayslipGenerator()
        payslips = payslip_generator.generate_payslips(salary_dtos)
        if not payslips:
            raise HTTPException(status_code=500, detail="Failed to generate any payslips")
        print(f"✅ Successfully generated {len(payslips)} payslips")

        #send mail with attachment
        updated_excel_bytes = send_mail_and_write_excel_status(
            salary_dtos=salary_dtos,
            payslips=payslips,
            mailuser=mailuser,
            mailpass=mailpass,
            file_bytes=content
        )

        return StreamingResponse(BytesIO(updated_excel_bytes),
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f"attachment; filename=ket_qua.xlsx"}
    )
        
    except Exception as e:
        print(f"❌ Error in send_salary_notification: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")
