import pandas as pd
from tkinter import messagebox
from Applications.log_writer import logger
from io import BytesIO
from typing import List
from Models.salary_dto import SalaryDTO
from Models.constants import TitleSalaryExcel
from Models.appconfig_dto import ExcelTitleDTO
from Applications.appconfig_helper import read_userconfig

#Đọc file excel và chuyển đổi thành danh sách SalaryDTO
def read_excel(file_bytes: bytes, folder_path:str):
    salary_dtos = []
    try:
        excelData = pd.read_excel(BytesIO(file_bytes), engine='openpyxl',dtype={TitleSalaryExcel.CCCD: str})
    except Exception as e:
        logger.error(f"Lỗi trong tại hàm read_excel: {str(e)}")
    #đọc tiêu đề cột từ file cấu hình
    try:
        isVerify, userconfig = read_userconfig(folder_path)
        if not isVerify:
            return isVerify, None
    except Exception as e:
        logger.error(f"Lỗi trong tại hàm read_userconfig: {str(e)}")
        return True, None

    excel_config = userconfig.cau_hinh_excel if userconfig else ExcelTitleDTO(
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
        )
    
    try:
        for index, row in excelData.iterrows():
            # Mã nhân viên
            salary_dto = SalaryDTO(
                # Mã nhân viên
                employee_code=row[excel_config.ma_nhan_vien],

                # Họ và tên
                employee_fullname=row[excel_config.ho_va_ten],

                # Chức vụ
                employee_position=row[excel_config.chuc_vu],

                # Email
                employee_email=row[excel_config.email],

                # Ngày vào
                entry_date=row[excel_config.ngay_vao],

                # Tổng công tiêu chuẩn
                standard_labor=row[excel_config.tong_cong_tieu_chuan],

                # Ngày công thực tế tính lương
                actual_labor=row[excel_config.ngay_cong_thuc_te_tinh_luong],

                # Tổng ngày làm việc thực tế
                actual_work_days=row[excel_config.tong_ngay_lam_viec_thuc_te],

                # Tổng ngày nghỉ không hưởng lương
                total_unpaid_leave_days=row[excel_config.tong_ngay_nghi_khong_huong_luong],

                # Lương cơ bản thực tế
                actual_basic_salary=row[excel_config.luong_co_ban_thuc_te],

                # Thưởng hiệu quả công việc thực tế
                actual_work_efficiency_score=row[excel_config.thuong_hieu_qua_cong_viec_thuc_te],

                # Phụ cấp đặc thù công việc thực tế
                actual_allowance=row[excel_config.phu_cap_dac_thu_cong_viec_thuc_te],

                # Lương cơ bản tiêu chuẩn
                standard_basic_salary=row[excel_config.luong_co_ban_tieu_chuan],

                # Thưởng hiệu quả công việc tiêu chuẩn
                standard_work_efficiency_score=row[excel_config.thuong_hieu_qua_cong_viec_tieu_chuan],

                # Phụ cấp đặc thù công việc tiêu chuẩn
                standard_allowance=row[excel_config.phu_cap_dac_thu_cong_viec_tieu_chuan],

                # Hỗ trợ ăn ca
                meal_support=row[excel_config.ho_tro_an_ca],

                # Hỗ trợ gửi xe
                parking_support=row[excel_config.ho_tro_gui_xe],

                # Phúc lợi
                welfare=row[excel_config.phuc_loi],

                # Các khoản khác
                other_amounts=row[excel_config.cac_khoan_khac ],

                # Tổng thu nhập tháng
                total_salary=row[excel_config.tong_thu_nhap_thang],

                # BHXH và chi phí công đoàn
                bhxh_amount=row[excel_config.bhxh_va_cd_phi],

                # Thuế TNCN
                tncn_tax=row[excel_config.thue_tncn],

                # Tổng các khoản trừ
                total_deduction=row[excel_config.tong_cac_khoan_tru],

                # Khấu trừ tạm ứng
                advance_deduction=row[excel_config.khau_tru_tam_ung],

                # Truy lĩnh sau thuế
                net_back_pay=row[excel_config.truy_linh_sau_thue],

                # Các khoản truy thu khác
                other_recoveries=row[excel_config.cac_khoan_truy_thu_khac],

                # Thực lĩnh
                net_salary=row[excel_config.thuc_linh],

                # Tên file subject
                file_subject=row[excel_config.ten_file_subject],

                # CCCD
                CCCD=row[excel_config.cccd],

                # Tháng
                month=row[excel_config.thang].month,

                # Năm
                year=row[excel_config.thang].year
            )
            salary_dtos.append(salary_dto)
        
        return True, salary_dtos    
    except Exception as e:
        logger.error(f"Không tìm thấy cột: {str(e)}")
