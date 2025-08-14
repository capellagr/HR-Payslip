from dataclasses import dataclass

@dataclass
class AppConfigDTO:
    email_from:str
    username:str
    password:str
    encryption_key:str
    folder_save_pdf:str

@dataclass
class BodyEmailDTO:  
    kinh_gui:str
    noi_dung:str
    huong_dan:str
    lien_lac:str
    chu_ky:str  

@dataclass
class ExcelTitleDTO:
    stt:str # "STT"
    ma_nhan_vien:str # "Mã nhân viên"
    ho_va_ten:str # "Họ và tên"
    chuc_vu:str # "Chức vụ"
    email:str # "Email"
    ngay_vao:str # "Ngày vào"
    tong_cong_tieu_chuan:str # "Tổng công tiêu chuẩn"
    ngay_cong_thuc_te_tinh_luong:str # "Ngày công thực tế tính lương"
    tong_ngay_lam_viec_thuc_te:str # "Tổng ngày làm việc thực tế"
    tong_ngay_nghi_khong_huong_luong:str # "Tổng ngày nghỉ không hưởng lương"
    luong_co_ban_thuc_te:str # "Lương cơ bản (thực tế)"
    thuong_hieu_qua_cong_viec_thuc_te:str # "Thưởng hiệu quả công việc (thực tế)"
    phu_cap_dac_thu_cong_viec_thuc_te:str # "Phụ cấp đặc thù công việc (thực tế)"
    luong_co_ban_tieu_chuan:str # "Lương cơ bản (tiêu chuẩn)"
    thuong_hieu_qua_cong_viec_tieu_chuan:str # "Thưởng hiệu quả công việc (tiêu chuẩn)"
    phu_cap_dac_thu_cong_viec_tieu_chuan:str # "Phụ cấp đặc thù công việc (tiêu chuẩn)"
    ho_tro_an_ca:str # "Hỗ trợ ăn ca"
    ho_tro_gui_xe:str # "Hỗ trợ gửi xe"
    phuc_loi:str # "Phúc lợi Lễ/Tết /Truy thu truy lĩnh lương/ Phép chưa nghỉ"
    cac_khoan_khac:str # "Các khoản khác (truy lĩnh/tạm ứng,...)"
    tong_thu_nhap_thang:str # "Tổng thu nhâp tháng"
    bhxh_va_cd_phi:str # "BHXH (10.5%) và CĐ phí (0.5%) theo lương cơ bản"
    thue_tncn:str # "Thuế TNCN"
    tong_cac_khoan_tru:str # "Tổng các khoản trừ theo quy định"
    khau_tru_tam_ung:str # "Khấu trừ tạm ứng"
    truy_linh_sau_thue:str # "Truy lĩnh sau thuế (nếu có)"
    cac_khoan_truy_thu_khac:str # "Các khoản truy thu khác (Quyết toán thuế TNCN năm trước)"
    thuc_linh:str # "Thực lĩnh"
    ten_file_subject:str # "Tên file/Subject"
    cccd:str # "Số CCCD"
    thang:str # "Tháng"

@dataclass
class SalaryTemplateDTO:
    @dataclass
    class Header:
        kinh_gui: str
        thong_bao: str
        phieu_luong: str
        ma_nhan_vien: str
        ho_va_ten: str
        ngay_vao: str
        chuc_danh: str

    @dataclass
    class Workday:
        thong_tin_ngay_cong: str
        tong_cong_tieu_chuan: str
        tong_ngay_cong_thuc_te_tinh_luong: str
        tong_ngay_nghi_khong_huong_luong: str

    @dataclass
    class Salary:
        tong_thu_nhap: str
        luong_co_ban: str
        thuong_hieu_cong_viec: str
        phu_cap_dac_thu_cong_viec: str
        ho_tro_an_ca: str
        tien_an:str
        ho_tro_gui_xe: str
        tien_gui_xe: str
        phuc_loi: str
        cac_khoan_khac: str
        tieu_chuan: str
        thuc_te: str

    @dataclass
    class Deduction:
        cac_khoan_tru_theo_quy_dinh: str
        bhxh_va_cd_phi: str
        thue_tncn: str
        khau_tru_tam_ung: str
        cac_khoan_truy_thu: str

    tieu_de: Header
    thong_tin_ngay_cong: Workday
    tong_thu_nhap: Salary
    cac_khoan_tru: Deduction
    thu_nhap_thuc_linh: str
    note:str

@dataclass
class UserConfigDTO: 
    cau_hinh_email: BodyEmailDTO
    cau_hinh_excel: ExcelTitleDTO
    cau_hinh_pdf: SalaryTemplateDTO
    
