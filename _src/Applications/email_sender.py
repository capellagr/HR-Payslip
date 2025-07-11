import smtplib
from email.message import EmailMessage
from Models.constants import EmailConfigure as ec
from Models.salary_dto import SalaryDTO
from typing import List
from io import BytesIO
from openpyxl.styles import PatternFill, Font, Border, Side
from openpyxl import load_workbook

def send_mail_and_write_excel_status(
        salary_dtos:List[SalaryDTO],
        payslips: List[tuple],
        mailuser: str,
        mailpass: str,
        file_bytes: bytes
) -> bytes:
    #Read Excel file
    wb = load_workbook(BytesIO(file_bytes))
    ws = wb.active

    # Xác định vị trí cột mới
    max_col = ws.max_column
    status_col = max_col + 1
    notification_col = status_col + 1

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
    # Ghi tiêu đề cột Thông Báo
    notification_header_cell =  ws.cell(row=1, column=notification_col, value='Thông báo lỗi')
    notification_header_cell.fill = header_fill
    notification_header_cell.font = header_font
    notification_header_cell.border = thin_border

    # Định dạng font và màu sắc
    font_success = Font(color="006100", bold=True)
    font_fail = Font(color="9C0006", bold=True)

    #send mail with attachment
    if(len(salary_dtos) == len(payslips)):
        for i, row in enumerate(range(2, ws.max_row + 1), start=0):
            salary_dto = salary_dtos[i]
            paylip = payslips[i]
            filename, filecontent = paylip

            msg: str = ""
            msg = send_email_with_attachment(
                    sender_email=mailuser,
                    sender_password=mailpass,
                    recipient_email=salary_dto.employee_email,
                    subject= salary_dto.file_subject,
                    file_bytes=filecontent,
                    filename=filename,
                    month=salary_dto.month,
                    year=salary_dto.year
                )
            status = 'OK' if len(msg) == 0 else 'NOK'

        # Ghi thông tin vào ô trạng thái
        status_cell = ws.cell(row=row, column=status_col, value=status)
        status_cell.font = font_success if status == 'OK' else font_fail
        status_cell.border = thin_border
        # Ghi thông tin vào ô thông báo
        notification_cell = ws.cell(row=row, column=notification_col, value=msg)
        notification_cell.border = thin_border

    else:
        print("❌ Mismatch between salary records and generated payslips")

    # Write the updated DataFrame back to an Excel file
    output_stream = BytesIO()
    wb.save(output_stream)
    output_stream.seek(0)
    return output_stream.read()

# Sends an email with an attachment using SMTP
def send_email_with_attachment(
        sender_email: str,
        sender_password: str,
        recipient_email: str,
        subject: str,
        file_bytes: bytes,
        filename: str,
        month: int,
        year: int
) -> str:
    msg = EmailMessage()
    msg['From'] = sender_email
    msg['To'] = recipient_email
    msg['Subject'] = subject
    msg.set_content(ec.HTML_BODY.format(month=month, year=year), subtype='html')

    # Add the file as an attachment
    msg.add_attachment(
        file_bytes,
        maintype=ec.MAIN_TYPE,
        subtype=ec.SUB_TYPE,
        filename=filename
    )

    # Send the email using SMTP
    # Using Office365 SMTP server
    try:
        with smtplib.SMTP(ec.SMTP_SERVER, ec.SMTP_PORT) as smtp:
            smtp.starttls()
            smtp.login(sender_email, sender_password)
            smtp.send_message(msg)
        return ""
    except Exception as e:
        return f"Lỗi gửi mail: {e}" 



