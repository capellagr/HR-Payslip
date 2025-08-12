from dataclasses import dataclass

APP_TITLE = "CPG Salary Dispatcher API"
APP_DESCRIPTION = "CPG Salary Dispatcher API"
APP_VERSION = "1.0.0" 

@dataclass
class EmailConfigure:
    SMTP_SERVER: str = "smtp.office365.com"
    SMTP_PORT: int = 587
    MAIN_TYPE: str = "application"
    SUB_TYPE: str = "pdf"
    DEAR:str = "Kính gửi Anh/Chị,"
    CONTENT:str = "Phòng Quản trị Nhân sự xin gửi Anh/Chị Phiếu lương tháng {month} năm {year} được bảo mật bằng mật khẩu để đảm bảo an toàn thông tin. Để xem thông tin chi tiết các khoản thu nhập, khấu trừ phát sinh trong kỳ, Anh/Chị vui lòng nhập mật khẩu là số CMND/CCCD cá nhân hoặc số hộ chiếu"
    GUIDELINE:str = "Trường hợp cần được làm rõ thông tin, Anh/Chị vui lòng liên hệ đầu mối hỗ trợ của Phòng Quản trị Nhân sự để được giải đáp."
    CONTACT:str = "Đầu mối hỗ trợ: Ms Hoàng Thị Hường - Tel: 0982359689 – Email: huong.ht@capella.com.vn"
    SIGNATURE:str = "Trân trọng cảm ơn./."

    @staticmethod
    def generate_email_body(dear:str, content:str, guideline:str, contact:str, signature:str)-> str: 
        return f"""
        <html>
            <body>
                <b>{dear}</b>
                <p>{content}</p>
                <p>{guideline}</p>
                <p>{contact}</p>
                <p>{signature}</p>
            </body>
        </html>
        """

@dataclass
class TitleSalaryExcel:
    STT = "STT"
    EMPLOYEE_CODE = "Mã nhân viên"
    EMPLOYEE_FULLNAME = "Họ và tên"
    EMPLOYEE_POSITION = "Chức vụ"
    EMPLOYEE_EMAIL = "Email"
    ENTRY_DATE = "Ngày vào"
    STANDARD_LABOR = "Tổng công tiêu chuẩn"
    ACTUAL_LABOR = "Ngày công thực tế tính lương"
    ACTUAL_WORK_DAYS = "Tổng ngày làm việc thực tế"
    TOTAL_UNPAID_LEAVE_DAYS = "Tổng ngày nghỉ không hưởng lương"
    ACTUAL_BASIC_SALARY = "Lương cơ bản (thực tế)"
    ACTUAL_WORK_EFFICIENCY_SCORE = "Thưởng hiệu quả công việc (thực tế)"
    ACTUAL_ALLOWANCE = "Phụ cấp đặc thù công việc (thực tế)"
    STANDARD_BASIC_SALARY = "Lương cơ bản (tiêu chuẩn)"
    STANDARD_WORK_EFFICIENCY_SCORE = "Thưởng hiệu quả công việc (tiêu chuẩn)"
    STANDARD_ALLOWANCE = "Phụ cấp đặc thù công việc (tiêu chuẩn)"
    MEAL_SUPPORT = "Hỗ trợ ăn ca"
    PARKING_SUPPORT = "Hỗ trợ gửi xe"
    WELFARE = "Phúc lợi Lễ/Tết /Truy thu truy lĩnh lương/ Phép chưa nghỉ"
    OTHER_AMOUNTS = "Các khoản khác (truy lĩnh/tạm ứng,…)"
    TOTAL_SALARY = "Tổng thu nhâp tháng"
    BHXH_AMOUNT = "BHXH (10.5%) và CĐ phí (0.5%) theo lương cơ bản"
    TNCN_TAX = "Thuế TNCN"
    TOTAL_DEDUCTION = "Tổng các khoản trừ theo quy định"
    ADVANCE_DEDUCTION = "Khấu trừ tạm ứng"
    NET_BACK_PAY = "Truy lĩnh sau thuế (nếu có)"
    OTHER_RECOVERIES = "Các khoản truy thu khác (Quyết toán thuế TNCN năm trước)"
    NET_SALARY = "Thực lĩnh"
    FILE_SUBJECT = "Tên file/Subject"
    CCCD = "Số CCCD"
    MONTH = "Tháng"