from Applications.excel_reader import read_excel
from Applications.payslip_generator import PayslipGenerator
from Applications.email_sender import send_mail_and_write_excel_status
from tkinter import messagebox

def send_salary_notification(mailuser:str, mailpass:str, mailfrom:str, folder_path:str, file_bytes: bytes)-> bytes:
    try:
        # Read Excel file
        salary_dtos = read_excel(file_bytes)
        print(f"mail pass:{mailpass}")
        if not salary_dtos:
           messagebox.showerror("Lỗi đọc file","Lỗi đọc file excel. Vui lòng liên hệ quản trị viên")
        
        # Generate payslips
        payslip_generator = PayslipGenerator()
        payslips = payslip_generator.generate_payslips(salary_dtos)
        if not payslips:
            messagebox.showerror("Lỗi tạo PDF","Lỗi tạo mẫu pdf. Vui lòng liên hệ quản trị viên.")

        #send mail with attachment
        updated_excel_bytes = send_mail_and_write_excel_status(
            salary_dtos=salary_dtos,
            payslips=payslips,
            mailuser=mailuser,
            mailpass=mailpass,
            mailfrom=mailfrom,
            file_bytes=file_bytes
        )

        #saving file pdf to folder selected
        isSaved = PayslipGenerator.save_payslip(folder_path,f"{salary_dtos[0].file_subject}", payslips)
        if(isSaved is False):
           messagebox.showwarning("Lỗi lưu file", "Lỗi lưu file PDF vào folder. Vui lòng liên hệ quản trị viên")

        return updated_excel_bytes
        
    except Exception as e:
        print(f"❌ Error in send_salary_notification: {str(e)}")
        messagebox.showerror("Error",f"Internal server error: {str(e)}")