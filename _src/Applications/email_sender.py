import smtplib
from Models import constants as constants
from Applications.log_writer import logger
from email.message import EmailMessage
from Models.constants import EmailConfigure as ec
from Models.salary_dto import SalaryDTO
from typing import List
from io import BytesIO
from openpyxl.styles import PatternFill, Font, Border, Side, Alignment
from openpyxl.utils import get_column_letter
from openpyxl import load_workbook
from tkinter import messagebox
from Applications.appconfig_helper import read_userconfig, write_appconfig, write_userconfig
from Models.appconfig_dto import AppConfigDTO, UserConfigDTO, BodyEmailDTO, ExcelTitleDTO, SalaryTemplateDTO

#Hàm gửi email và ghi log ra file excel
def send_mail_and_write_excel_status(
        salary_dtos:List[SalaryDTO],
        payslips: List[tuple],
        mailuser: str,
        mailpass: str,
        mailfrom:str,
        file_bytes: bytes,
        folder_path: str
) -> bytes:
    #Đọc nội dung file excel
    wb = load_workbook(BytesIO(file_bytes))
    ws = wb.active

    # Xác định vị trí cột mới
    max_col = ws.max_column
    status_col = max_col + 1
    notification_col = status_col + 1

    ws.column_dimensions[get_column_letter(status_col)].width = 20
    ws.column_dimensions[get_column_letter(notification_col)].width = 80

    header_fill = PatternFill(start_color="daf2d0", end_color="daf2d0", fill_type="solid")
    header_font = Font(name='Times New Roman')
    thin_border = Border(
    left=Side(style='thin', color='000000'),
    right=Side(style='thin', color='000000'),
    top=Side(style='thin', color='000000'),
    bottom=Side(style='thin', color='000000')
    )

    # Ghi tiêu đề cột Trạng Thái
    status_header_cell = ws.cell(row=1, column=status_col, value='Trạng Thái')
    status_header_cell.fill = header_fill
    status_header_cell.font = header_font
    status_header_cell.border = thin_border
    status_header_cell.alignment = Alignment(horizontal='center')
    # Ghi tiêu đề cột Thông Báo
    notification_header_cell =  ws.cell(row=1, column=notification_col, value='Thông báo lỗi')
    notification_header_cell.fill = header_fill
    notification_header_cell.font = header_font
    notification_header_cell.border = thin_border
    notification_header_cell.alignment = Alignment(horizontal='center')

    # Định dạng font và màu sắc
    font_success = Font(color="006100", bold=True)
    font_fail = Font(color="9C0006", bold=True)

    #Gửi từng email một
    if(len(salary_dtos) == len(payslips)):
        #Đọc file userconfig.json
        isVerify, userconfig = read_userconfig(folder_path)
        if not isVerify:
            messagebox.showwarning("Cấu hình nguy hiểm", "File cấu hình userconfig.json chứa ký tự đặc biệt và từ khóa nguy hiểm. Vui lòng báo lại quản trị viên.")
            return
        #Lấy nội dung email từ cấu hình
        if(userconfig):
            htmlBody = ec.generate_email_body(userconfig.cau_hinh_email.kinh_gui,
                                              userconfig.cau_hinh_email.noi_dung.format(month=salary_dtos[0].month, year=salary_dtos[0].year), 
                                              userconfig.cau_hinh_email.huong_dan, 
                                              userconfig.cau_hinh_email.lien_lac,
                                              userconfig.cau_hinh_email.chu_ky)
        else:
            htmlBody = ec.generate_email_body(ec.DEAR, 
                                              ec.CONTENT.format(month=salary_dtos[0].month, year=salary_dtos[0].year), 
                                              ec.GUIDELINE,
                                              ec.CONTACT, 
                                              ec.SIGNATURE)

        for i, row in enumerate(range(2, ws.max_row + 1), start=0):
            salary_dto = salary_dtos[i]
            paylip = payslips[i]
            filename, filecontent = paylip

            msg: str = ""
            msg = send_email_with_attachment(
                    from_address=mailfrom,
                    sender_email=mailuser,
                    sender_password=mailpass,
                    recipient_email=salary_dto.employee_email,
                    subject= salary_dto.file_subject,
                    file_bytes=filecontent,
                    filename=filename,
                    htmlBody=htmlBody
                )
            
            # bắt lỗi xác thực và phân quyền
            if msg == "535":
                messagebox.showerror("Lỗi", "Tài khoản hoặc mật khẩu không chính xác. Vui lòng kiểm tra lại.")
                return None
            elif msg == "550":
                messagebox.showerror("Lỗi","Tài khoản không có quyền gửi email. Vui lòng kiểm tra lại.")
            elif msg == "554":
                messagebox.showerror("Lỗi",f"Tài khoản {mailuser} không cho phép gửi email bằng địa chỉ {mailfrom}. Vui lòng kiểm tra lại.")
                return None
            
            status = 'OK' if len(msg) == 0 else 'NOK'

            # Ghi thông tin vào ô trạng thái
            status_cell = ws.cell(row=row, column=status_col, value=status)
            status_cell.font = font_success if status == 'OK' else font_fail
            status_cell.border = thin_border
            status_cell.alignment = Alignment(horizontal='center')
            # Ghi thông tin vào ô thông báo
            notification_cell = ws.cell(row=row, column=notification_col, value=msg)
            notification_cell.border = thin_border
            notification_cell.alignment = Alignment(wrap_text=True)

    else:
        messagebox.showerror("Lỗi", "Số lượng bản ghi lương và dữ liệu danh sách phiếu lương không khớp. Vui lòng báo cáo với quản trị viên.")
        logger.error(f"Số lượng bản ghi đọc từ file excel: {len(salary_dtos)} và dữ liệu danh sách phiếu lương {len(payslips)} không bằng nhau.")
        return None

    # Ghi ra file excel
    output_stream = BytesIO()
    wb.save(output_stream)
    output_stream.seek(0)

    #lưu thông tin cấu hình vào file  appconfig.json
    appconfig = AppConfigDTO(
        email_from=mailfrom,
        username=mailuser,
        password=mailpass,
        encryption_key='', # Mã hóa mật khẩu sẽ được thực hiện trong hàm ghi cấu hình
        folder_save_pdf=folder_path
    )
    appmsg =write_appconfig(appconfig)
    if(len(appmsg) > 0): 
        messagebox.showerror("Lỗi", "Lỗi ghi cấu hình vào appconfig. Vui lòng liên hệ quản trị viên.")
        return None
    
    #lưu thông tin cấu hình vào file userconfig.json
    userconfig = constants.USER_CONFIG
    usermsg =write_userconfig(folder_path, userconfig)
    if(len(usermsg) > 0): 
        messagebox.showerror("Lỗi", "Lỗi ghi cấu hình user config. Vui lòng liên hệ quản trị viên.")
        return None

    return output_stream.read()

# Hàm gửi mail có đính kèm file
def send_email_with_attachment(
        from_address:str,
        sender_email: str,
        sender_password: str,
        recipient_email: str,
        subject: str,
        file_bytes: bytes,
        filename: str,
        htmlBody: str
) -> str:
    msg = EmailMessage()
    msg['From'] = from_address if from_address else sender_email
    msg['To'] = recipient_email
    msg['Subject'] = subject

    msg.set_content(htmlBody, subtype='html')

    # Đính kèm file
    msg.add_attachment(
        file_bytes,
        maintype=ec.MAIN_TYPE,
        subtype=ec.SUB_TYPE,
        filename=filename
    )

    # gửi email sử dụng SMTP
    # Dùng Office365 SMTP server
    try:
        with smtplib.SMTP(ec.SMTP_SERVER, ec.SMTP_PORT) as smtp:
            smtp.starttls()
            smtp.login(sender_email, sender_password)
            smtp.send_message(msg)
        return ""
    except Exception as e:
        logger.error(f"Lỗi gửi email đến {recipient_email}: {e}")
        if( hasattr(e, 'smtp_code') and (e.smtp_code == 535 or e.smtp_code == 550 or e.smtp_code == 554)):
            return str(e.smtp_code)
        
        return f"Lỗi gửi email đến {recipient_email}: {e}"



