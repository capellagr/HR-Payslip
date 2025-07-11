from dataclasses import dataclass

@dataclass
class SalaryDTO:
    employee_code:str
    employee_fullname:str
    employee_position:str
    employee_email:str
    entry_date:str
    standard_labor:float #cong tieu chuan
    actual_labor:float #cong thuc te
    actual_work_days:float #so ngay lam viec thuc te
    total_unpaid_leave_days:float #so ngay nghi khong luong
    
    actual_basic_salary:float #luong co ban thuc te
    actual_work_efficiency_score:float #thưuong hieu qua cong viec thuc te
    actual_allowance :float #phu cap thuc te
    standard_basic_salary:float #luong co ban tieu chuan
    standard_work_efficiency_score:float #thuong hieu qua cong viec tieu chuan
    standard_allowance:float #phu cap tieu chuan

    meal_support :float #tro cap an
    parking_support:float #tro cap xang xe
    welfare :float #tro cap phuc loi
    other_amounts :float #cac khoan thu nhap khac
    total_salary :float #tong luong
    bhxh_amount:float #bao hiem xa hoi
    tncn_tax:float #thue thu nhap ca nhan
    total_deduction :float #tong khoan tru
    advance_deduction :float #khoan tam tru
    net_back_pay :float #so tien phai tra lai
    other_recoveries :float #cac khoan truy thu khac
    net_salary :float #tong so tien thuc linh
    file_subject:str #ten file
    CCCD:str #so chung minh nhan dan
    month:int #thang
    year:int #nam