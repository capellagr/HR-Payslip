from dataclasses import dataclass
from Models.appconfig_dto import UserConfigDTO, BodyEmailDTO, ExcelTitleDTO, SalaryTemplateDTO
import regex
@dataclass
class EmailConfigure:
    SMTP_SERVER = "smtp.office365.com"
    SMTP_PORT = 587
    MAIN_TYPE = "application"
    SUB_TYPE = "pdf"
    DEAR= "Kính gửi Anh/Chị,"
    CONTENT= "Phòng Quản trị Nhân sự xin gửi Anh/Chị Phiếu lương tháng {month} năm {year} được bảo mật bằng mật khẩu để đảm bảo an toàn thông tin. Để xem thông tin chi tiết các khoản thu nhập, khấu trừ phát sinh trong kỳ, Anh/Chị vui lòng nhập mật khẩu là số CMND/CCCD cá nhân hoặc số hộ chiếu"
    GUIDELINE= "Trường hợp cần được làm rõ thông tin, Anh/Chị vui lòng liên hệ đầu mối hỗ trợ của Phòng Quản trị Nhân sự để được giải đáp."
    CONTACT= "Đầu mối hỗ trợ: Ms Hoàng Thị Hường - Tel: 0982359689 – Email: huong.ht@capella.com.vn"
    SIGNATURE= "Trân trọng cảm ơn./."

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

@dataclass 
class PdfTemplate:
    KINH_GUI = "Kính gửi: Anh/chị"
    THONG_BAO = "Phòng Quản trị Nhân sự - Ban Quản trị Nguồn Nhân lực trân trọng gửi tới anh/chị thông tin chi tiết về thu nhập @month@, cụ thể như sau:"
    TIEU_DE = "PHIẾU LƯƠNG THÁNG"
    MA_NHAN_VIEN = "Mã nhân viên:"
    HO_VA_TEN = "Họ và tên:"
    NGAY_VAO = "Ngày vào làm việc:"
    CHUC_DANH = "Chức danh:"
    THONG_TIN_NGAY_CONG:str= "I. THÔNG TIN VỀ NGÀY CÔNG"
    TONG_CONG_TIEU_CHUAN = "Tổng công tiêu chuẩn:"
    TONG_NGAY_CONG_THUC_TE_TINH_LUONG = "Tổng ngày công thực tế tính lương:"
    TONG_NGAY_LAM_VIEC_THUC_TE = "Tổng ngày làm việc thực tế:"
    TONG_NGAY_NGHI_KHONG_HUONG_LUONG = "Tổng ngày nghỉ không hưởng lương:"
    TONG_THU_NHAP = "II. TỔNG THU NHẬP"
    TIEU_CHUAN = "Tiêu chuẩn"
    THUC_TE = "Thực tế"
    LUONG_CO_BAN = "1. Lương cơ bản"
    THUONG_HIEU_CONG_VIEC = "2. Thưởng hiệu quả công việc"
    PHU_CAP_DAC_THU_CONG_VIEC = "3. Phụ cấp đặc thù công việc"
    HO_TRO_AN_CA = "4. Hỗ trợ ăn ca"
    TIEN_AN = "35,000/ngày"
    HO_TRO_GUI_XE = "5. Hỗ trợ gửi xe"
    TIEN_GUI_XE = "200,000/tháng"
    PHUC_LOI = "6. Thưởng Lễ / Tết khác/Truy lĩnh lương"
    CAC_KHOAN_KHAC = "7. Các khoản khác (truy lĩnh/tạm ứng...)"
    CAC_KHOAN_TRU = "III. CÁC KHOẢN TRỪ THEO QUY ĐỊNH"
    BHXH_VA_CD_PHI = "1. BHXH (10.5%) và CĐ phí (0.5%) theo lương cơ bản"
    THUE_TNCN = "2. Thuế TNCN"
    KHAU_TRU_TAM_UNG = "3. Khấu trừ tạm ứng"
    CAC_KHOAN_TRUY_THU_KHAC = "4. Các khoản truy thu khác (nếu có)"
    THU_NHAP_THUC_LINH = "IV. THU NHẬP THỰC LĨNH (II-III)"
    LUU_Y = """`Lưu ý:`
`- Theo quy định của pháp luật, từ 01/07/2025 mức đóng đoàn phí công đoàn hàng tháng giảm từ 1% xuống bằng 0.5% tiền lương
đóng BHXH và tối đa không quá 10% lương cơ sở (tối đa 234,000).`
`- Mọi thắc mắc Anh/chị vui lòng liên hệ Ms Hoàng Thị Hường – Tel: 0982359689 – Email:`
`huong.ht@capella.com.vn.`
`- CBNV có trách nhiệm bảo mật phần lương chi tiết của mình. Trường hợp tiết lộ cho bên thứ 3 hoặc cố tình tìm hiểu lương của
người khác sẽ bị xử lý kỷ luật như trường hợp tiết lộ bí mật kinh doanh của Công ty./.`"""

    @staticmethod
    def extract_backtick_strings(text: str):
        return regex.findall(r'`([^`]*)`', text, flags=regex.DOTALL)
#Cấu hình chung ứng dụng
APP_TITLE = "CPG Salary Dispatcher API"
APP_DESCRIPTION = "CPG Salary Dispatcher API"
APP_VERSION = "1.0.0" 
USER_CONFIG = UserConfigDTO(
        cau_hinh_email= BodyEmailDTO(
            kinh_gui=EmailConfigure.DEAR,
            noi_dung=EmailConfigure.CONTENT,
            lien_lac=EmailConfigure.CONTACT,
            huong_dan=EmailConfigure.GUIDELINE,
            chu_ky=EmailConfigure.SIGNATURE
        ),
        cau_hinh_excel= ExcelTitleDTO(
            stt=TitleSalaryExcel.STT,
            ma_nhan_vien=TitleSalaryExcel.EMPLOYEE_CODE,
            ho_va_ten=TitleSalaryExcel.EMPLOYEE_FULLNAME,
            chuc_vu=TitleSalaryExcel.EMPLOYEE_POSITION,
            email=TitleSalaryExcel.EMPLOYEE_EMAIL,
            ngay_vao=TitleSalaryExcel.ENTRY_DATE,
            tong_cong_tieu_chuan=TitleSalaryExcel.STANDARD_LABOR,
            ngay_cong_thuc_te_tinh_luong=TitleSalaryExcel.ACTUAL_LABOR,
            tong_ngay_lam_viec_thuc_te=TitleSalaryExcel.ACTUAL_WORK_DAYS,
            tong_ngay_nghi_khong_huong_luong=TitleSalaryExcel.TOTAL_UNPAID_LEAVE_DAYS,
            luong_co_ban_thuc_te=TitleSalaryExcel.ACTUAL_BASIC_SALARY,
            thuong_hieu_qua_cong_viec_thuc_te=TitleSalaryExcel.ACTUAL_WORK_EFFICIENCY_SCORE,
            phu_cap_dac_thu_cong_viec_thuc_te=TitleSalaryExcel.ACTUAL_ALLOWANCE,
            luong_co_ban_tieu_chuan=TitleSalaryExcel.STANDARD_BASIC_SALARY, 
            thuong_hieu_qua_cong_viec_tieu_chuan=TitleSalaryExcel.STANDARD_WORK_EFFICIENCY_SCORE,
            phu_cap_dac_thu_cong_viec_tieu_chuan=TitleSalaryExcel.STANDARD_ALLOWANCE,
            ho_tro_an_ca=TitleSalaryExcel.MEAL_SUPPORT,
            ho_tro_gui_xe=TitleSalaryExcel.PARKING_SUPPORT,
            phuc_loi=TitleSalaryExcel.WELFARE,
            cac_khoan_khac=TitleSalaryExcel.OTHER_AMOUNTS,
            tong_thu_nhap_thang=TitleSalaryExcel.TOTAL_SALARY,
            bhxh_va_cd_phi=TitleSalaryExcel.BHXH_AMOUNT,
            thue_tncn=TitleSalaryExcel.TNCN_TAX,
            tong_cac_khoan_tru=TitleSalaryExcel.TOTAL_DEDUCTION,
            khau_tru_tam_ung=TitleSalaryExcel.ADVANCE_DEDUCTION,
            truy_linh_sau_thue=TitleSalaryExcel.NET_BACK_PAY,
            cac_khoan_truy_thu_khac=TitleSalaryExcel.OTHER_RECOVERIES,
            thuc_linh=TitleSalaryExcel.NET_SALARY,
            ten_file_subject=TitleSalaryExcel.FILE_SUBJECT,
            cccd=TitleSalaryExcel.CCCD,
            thang=TitleSalaryExcel.MONTH
        ),
        cau_hinh_pdf= SalaryTemplateDTO(
            tieu_de=SalaryTemplateDTO.Header(
                kinh_gui= PdfTemplate.KINH_GUI,
                thong_bao=PdfTemplate.THONG_BAO,
                phieu_luong=PdfTemplate.TIEU_DE,
                ma_nhan_vien=PdfTemplate.MA_NHAN_VIEN,
                ho_va_ten=PdfTemplate.HO_VA_TEN,
                ngay_vao=PdfTemplate.NGAY_VAO,
                chuc_danh=PdfTemplate.CHUC_DANH,
            ),
            thong_tin_ngay_cong=SalaryTemplateDTO.Workday(
                thong_tin_ngay_cong=PdfTemplate.THONG_TIN_NGAY_CONG,
                tong_cong_tieu_chuan=PdfTemplate.TONG_CONG_TIEU_CHUAN,
                tong_ngay_cong_thuc_te_tinh_luong=PdfTemplate.TONG_NGAY_CONG_THUC_TE_TINH_LUONG,
                tong_ngay_nghi_khong_huong_luong=PdfTemplate.TONG_NGAY_NGHI_KHONG_HUONG_LUONG
            ),
            tong_thu_nhap=SalaryTemplateDTO.Salary(
                tong_thu_nhap=PdfTemplate.TONG_THU_NHAP,
                tieu_chuan= PdfTemplate.TIEU_CHUAN,
                thuc_te=PdfTemplate.THUC_TE,
                luong_co_ban=PdfTemplate.LUONG_CO_BAN,
                thuong_hieu_cong_viec=PdfTemplate.THUONG_HIEU_CONG_VIEC,
                phu_cap_dac_thu_cong_viec=PdfTemplate.PHU_CAP_DAC_THU_CONG_VIEC,
                ho_tro_an_ca=PdfTemplate.HO_TRO_AN_CA,
                tien_an=PdfTemplate.TIEN_AN,
                ho_tro_gui_xe=PdfTemplate.HO_TRO_GUI_XE,
                tien_gui_xe=PdfTemplate.TIEN_GUI_XE,
                phuc_loi=PdfTemplate.PHUC_LOI,
                cac_khoan_khac=PdfTemplate.CAC_KHOAN_KHAC
            ),
            cac_khoan_tru=SalaryTemplateDTO.Deduction(
                cac_khoan_tru_theo_quy_dinh=PdfTemplate.CAC_KHOAN_TRU,
                bhxh_va_cd_phi=PdfTemplate.BHXH_VA_CD_PHI,
                thue_tncn=PdfTemplate.THUE_TNCN,
                khau_tru_tam_ung=PdfTemplate.KHAU_TRU_TAM_UNG,
                cac_khoan_truy_thu=PdfTemplate.CAC_KHOAN_TRUY_THU_KHAC
            ),
            thu_nhap_thuc_linh=PdfTemplate.THU_NHAP_THUC_LINH,
            note=PdfTemplate.LUU_Y
        )
    )
    
#hàm check verify ký tự đầu vào    
def check_safe_input(user_input: str):
    # 1. Kiểm tra ký tự lạ
    ALLOWED_EXTRA = r"@+\-_%\.,;:!?()\[\]{}–—…`'\"/\n\r\u00A0"
    SAFE_PATTERN = regex.compile(
        rf"^[\p{{L}}\p{{N}}\p{{Zs}}{regex.escape(ALLOWED_EXTRA)}]*$",
        regex.UNICODE)
    
    for c in user_input:
        if not SAFE_PATTERN.match(c):
            return False, "Chứa ký tự không hợp lệ"

    # if not SAFE_PATTERN.match(user_input):
    #     return False, "Chứa ký tự không hợp lệ"

    # 2. Danh sách từ khóa nguy hiểm
    dangerous_keywords = [
        # Python
        'import', 'exec', 'eval', 'os', '__', 'lambda','eval', 'exec', 'compile', 'globals', 'locals',
        'getattr', 'setattr', 'delattr', 'vars', 'open', 'input', 'help', '__import__', 'os', 'sys',
        'subprocess', 'shutil', 'signal', 'resource','socket', 'ftplib', 'urllib', 'requests', 'http',
        'popen', 'pickle', 'marshal', 'cPickle', 'shelve'
        # HTML/JS
        '<script', '<iframe', '<img', 'javascript:', 'onerror', 'onload'
    ]

    lower_input = user_input.lower()
    for keyword in dangerous_keywords:
        if keyword in lower_input:
            return False, f"Chứa từ khóa cấm: {keyword}"

    return True, None 

def verify_json_values(data, path=""):
    """Duyệt đệ quy tất cả giá trị trong JSON và trả về danh sách lỗi"""
    errors = []

    if isinstance(data, dict):
        for key, value in data.items():
            errors.extend(verify_json_values(value, f"{path}.{key}" if path else key))
    elif isinstance(data, list):
        for idx, value in enumerate(data):
            errors.extend(verify_json_values(value, f"{path}[{idx}]"))
    elif isinstance(data, str):
        safe, reason = check_safe_input(data)
        if not safe:
            errors.append({
                "path": path,
                "reason": reason,
                "value": data
            })

    return errors

def find_invalid_chars():
    text = """@Lưu ý:@
@- Theo quy định của pháp luật, từ 01/07/2025 mức đóng đoàn phí công đoàn hàng tháng giảm từ 1% xuống bằng 0.5% tiền lương
đóng BHXH và tối đa không quá 10% lương cơ sở (tối đa 234,000).@
@- Mọi thắc mắc Anh/chị vui lòng liên hệ Ms Hoàng Thị Hường – Tel: 0982359689 – Email:@
@huong.ht@capella.com.vn.@
@- CBNV có trách nhiệm bảo mật phần lương chi tiết của mình. Trường hợp tiết lộ cho bên thứ 3 hoặc cố tình tìm hiểu lương của
người khác sẽ bị xử lý kỷ luật như trường hợp tiết lộ bí mật kinh doanh của Công ty./.@"""

    ALLOWED_EXTRA = r"@+\-_%\.,;:!?()\[\]{}–—…`'\"/\n\r\u00A0"
    SAFE_PATTERN = regex.compile(
    rf"^[\p{{L}}\p{{N}}\p{{Zs}}{regex.escape(ALLOWED_EXTRA)}]*$",
    regex.UNICODE)
    print(sorted(set(c for c in text if not SAFE_PATTERN.match(c))))


