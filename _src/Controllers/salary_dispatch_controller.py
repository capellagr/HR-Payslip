from tkinter import messagebox
from Applications.payslip_generator import PayslipGenerator
from Models.appconfig_dto import AppConfigDTO
from Models.constants import EmailConfigure as ec
from Applications.email_sender import send_mail_and_write_excel_status
from Applications.appconfig_helper import wirte_appconfig
from Applications.excel_reader import read_excel

def send_salary_notification(mailuser:str, mailpass:str, mailfrom:str, folder_path:str, file_bytes: bytes)-> bytes:
    try:
        # Đọc file excel
        salary_dtos = read_excel(file_bytes)
        if not salary_dtos:
           messagebox.showerror("Lỗi đọc file","Lỗi đọc file excel. Vui lòng liên hệ quản trị viên")
        
        # Tạo payslips
        payslip_generator = PayslipGenerator()
        payslips = payslip_generator.generate_payslips(salary_dtos)
        if not payslips:
            messagebox.showerror("Lỗi tạo PDF","Lỗi tạo mẫu pdf. Vui lòng liên hệ quản trị viên.")

        #Gửi email kèm file pdf
        updated_excel_bytes = send_mail_and_write_excel_status(
            salary_dtos=salary_dtos,
            payslips=payslips,
            mailuser=mailuser,
            mailpass=mailpass,
            mailfrom=mailfrom,
            file_bytes=file_bytes
        )

        #lưu thông tin cấu hình vào file json
        appconfig = AppConfigDTO(
            email_from=mailfrom,
            username=mailuser,
            folder_save_pdf=folder_path,
            email_body= ec.HTML_BODY
        )
        msg =wirte_appconfig(appconfig)
        if(len(msg) > 0): messagebox.showerror("Lỗi", "Lỗi ghi cấu hình. Vui lòng liên hệ quản trị viên.")
        
        #lưu file pdf vào folder đã chọn
        isSaved = PayslipGenerator.save_payslip(folder_path,f"{salary_dtos[0].file_subject}", payslips)
        if(isSaved is False):
           messagebox.showerror("Lỗi", "Lỗi lưu file PDF vào folder. Vui lòng liên hệ quản trị viên.")

        return updated_excel_bytes
        
    except Exception as e:
        print(f"❌ Lỗi trong hàm send_salary_notification với message: {str(e)}")
        messagebox.showerror("Error",f"Internal server error: {str(e)}")