from tkinter import messagebox
from Applications.log_writer import logger
from Applications.payslip_generator import PayslipGenerator
from Applications.email_sender import send_mail_and_write_excel_status
from Applications.excel_reader import read_excel

def send_salary_notification(mailuser:str, mailpass:str, mailfrom:str, folder_path:str, file_bytes: bytes)-> tuple[bytes, int, int]:
    try:
        # Đọc file excel
        isVerify, salary_dtos = read_excel(file_bytes, folder_path)
        if not isVerify:
            messagebox.showwarning("Cấu hình nguy hiểm", "File cấu hình userconfig.json chứa ký tự đặc biệt và từ khóa nguy hiểm. Vui lòng báo lại quản trị viên.")
            return
        if not salary_dtos:
           messagebox.showerror("Lỗi đọc file","Lỗi đọc file excel. Vui lòng liên hệ quản trị viên")
           return

        # Tạo payslips
        payslip_generator = PayslipGenerator()
        payslips = payslip_generator.generate_payslips(salary_dtos, folder_path)
        if not payslips:
            messagebox.showerror("Lỗi tạo PDF","Lỗi tạo mẫu pdf. Vui lòng liên hệ quản trị viên.")
            return

        #Gửi email kèm file pdf
        updated_excel_bytes = send_mail_and_write_excel_status(
            salary_dtos=salary_dtos,
            payslips=payslips,
            mailuser=mailuser,
            mailpass=mailpass,
            mailfrom=mailfrom,
            file_bytes=file_bytes,
            folder_path=folder_path
        )

        #lưu file pdf vào folder đã chọn
        isSaved = PayslipGenerator.save_payslip(folder_path,f"{salary_dtos[0].file_subject}", payslips)
        if(isSaved is False):
            messagebox.showerror("Lỗi", "Lỗi lưu file PDF vào folder. Vui lòng liên hệ quản trị viên.")
            return
        
        return updated_excel_bytes, salary_dtos[0].month, salary_dtos[0].year
        
    except Exception as e:
        messagebox.showerror("Error",f"Lỗi hệ thống. Vui lòng liên hệ quản trị viên.")