# Cpg-Salary-Dispatcher

## Mục đích sử dụng
Dự án **Cpg-Salary-Dispatcher** được xây dựng nhằm tự động hóa quá trình tính toán, tổng hợp và phân phối bảng lương cho nhân viên trong doanh nghiệp, giúp tiết kiệm thời gian và giảm thiểu sai sót.

## Các tính năng
- Nhập, xuất dữ liệu lương từ file Excel.
- Xuất file excel kết quả gửi mail
- Tạo báo cáo lương chi tiết cho từng nhân viên.
- Gửi bảng lương qua email cho nhân viên.
- Lưu lại file báo cáo lương vào folder cho người dùng
- Có cấu hình nội dung gửi mail cho người dùng thuận tiện thay đổi
- Có autofill và logger được lưu trong folder '_cpg_salary_dispatcher' của file tạm (%temp%)
- Giao diện người dùng thân thiện, dễ sử dụng.

## Các thư viện sử dụng
- `pandas` (đọc ghi file excel)
- `openpyxl` (hỗ trợ viết style cho file excel)
- `tkinter` (tạo giao diện)
- `smtplib` (gửi email)
- `ReportLab` (tạo file pdf)
- `PyPDF2` (tạo mật khẩu cho file pdf)
- `cryptography` (mã hóa mật khẩu)
- `pyinstaller` (đóng gói file .exe)
- Các thư viện Python tiêu chuẩn khác

## Cài đặt và đóng gói thành file exe

1. **Cài đặt các thư viện cần thiết:**
    > tất cả các thư viện được cả đặt ở môi trường ảo .venv

2. **Đóng gói project thành file exe:**
    ```bash
    pyinstaller --onefile --windowed salary_dispatch_form.py
    ```
    *Lưu ý:* để chạy câu lệnh đóng gói cần cd vào `_src/`
3. **File exe sẽ được tạo trong thư mục `dist/`.**

---

**Liên hệ:**  
Nếu có thắc mắc hoặc cần hỗ trợ, vui lòng liên hệ nhóm phát triển.
