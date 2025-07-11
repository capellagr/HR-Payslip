from Applications.excel_reader import read_excel
from Applications.payslip_generator import PayslipGenerator
from Applications.email_sender import send_mail_and_write_excel_status
from tkinter import messagebox

def send_salary_notification(mailuser:str, mailpass:str, file_bytes: bytes)-> bytes:
    try:
        # Read Excel file
        salary_dtos = read_excel(file_bytes)
        
        if not salary_dtos:
           messagebox.showerror("Error","No salary data found in Excel file")
        print(f"✅ Successfully read {len(salary_dtos)} salary records from Excel")
        
        # Generate payslips
        payslip_generator = PayslipGenerator()
        payslips = payslip_generator.generate_payslips(salary_dtos)
        if not payslips:
            messagebox.showerror("Error","Failed to generate any payslips")
        print(f"✅ Successfully generated {len(payslips)} payslips")

        #send mail with attachment
        updated_excel_bytes = send_mail_and_write_excel_status(
            salary_dtos=salary_dtos,
            payslips=payslips,
            mailuser=mailuser,
            mailpass=mailpass,
            file_bytes=file_bytes
        )

        return updated_excel_bytes
        
    except Exception as e:
        print(f"❌ Error in send_salary_notification: {str(e)}")
        messagebox.showerror("Error",f"Internal server error: {str(e)}")