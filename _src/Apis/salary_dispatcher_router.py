from fastapi import File, UploadFile, APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from Applications.excel_reader import read_excel
from Applications.payslip_generator import PayslipGenerator
import io
import zipfile
from typing import List

salary_dispatcher_router = APIRouter()

#Endpoint post handle notify salary
@salary_dispatcher_router.post("/send_salary_notification")
async def send_salary_notification(file: UploadFile = File(...)):
    try:
        # Read Excel file
        content = await file.read()
        salary_dtos = await read_excel(content)
        
        if not salary_dtos:
            raise HTTPException(status_code=400, detail="No salary data found in Excel file")
        
        print(f"✅ Successfully read {len(salary_dtos)} salary records from Excel")
        
        # Generate payslips
        payslip_generator = PayslipGenerator()
        payslips = payslip_generator.generate_payslips(salary_dtos)
        
        if not payslips:
            raise HTTPException(status_code=500, detail="Failed to generate any payslips")
        
        print(f"✅ Successfully generated {len(payslips)} payslips")
        
        # Create ZIP file containing all payslips
        zip_buffer = io.BytesIO()
        with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
            for filename, content in payslips:
                zip_file.writestr(filename, content)
        
        zip_buffer.seek(0)
        
        # Return ZIP file as streaming response
        return StreamingResponse(
            io.BytesIO(zip_buffer.getvalue()),
            media_type="application/zip",
            headers={"Content-Disposition": "attachment; filename=payslips.zip"}
        )
        
    except Exception as e:
        print(f"❌ Error in send_salary_notification: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

#Endpoint to test payslip generation for a single employee
@salary_dispatcher_router.post("/generate_single_payslip")
async def generate_single_payslip(file: UploadFile = File(...), employee_code: str = None):
    try:
        # Read Excel file
        content = await file.read()
        salary_dtos = await read_excel(content)
        
        if not salary_dtos:
            raise HTTPException(status_code=400, detail="No salary data found in Excel file")
        
        # Filter by employee code if provided
        if employee_code:
            filtered_dtos = [dto for dto in salary_dtos if str(dto.employee_code) == str(employee_code)]
            if not filtered_dtos:
                raise HTTPException(status_code=404, detail=f"Employee with code {employee_code} not found")
            salary_dto = filtered_dtos[0]
        else:
            salary_dto = salary_dtos[0]  # Use first employee if no code specified
        
        # Generate payslip
        payslip_generator = PayslipGenerator()
        payslip_content = payslip_generator.generate_pdf(salary_dto)
        
        filename = f"payslip_{salary_dto.employee_code}_{salary_dto.file_subject}.pdf"
        
        # Return PDF file as streaming response
        return StreamingResponse(
            io.BytesIO(payslip_content),
            media_type="application/pdf",
            headers={"Content-Disposition": f"attachment; filename={filename}"}
        )
        
    except Exception as e:
        print(f"❌ Error in generate_single_payslip: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")