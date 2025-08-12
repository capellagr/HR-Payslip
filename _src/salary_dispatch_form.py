import tkinter as tk
import os
import threading
from Applications.log_writer import logger
from tkinter import filedialog, messagebox, ttk
from Controllers.salary_dispatch_controller import send_salary_notification
from Applications.appconfig_helper import read_appconfig

#Khơi tạo giao diện
root = tk.Tk()
root.title("Gửi email thông báo bảng lương")
root.geometry("400x250")
root.resizable(False, False)

# Biến lưu dữ liệu
file_name_var = tk.StringVar()
short_path_var = tk.StringVar()
folder_path_var = tk.StringVar()
file_bytes_var = tk.Variable()

#tạo popup
def show_loader_popup():
    loader_win = tk.Toplevel(root)
    loader_win.title("Đang xử lý...")
    loader_win.geometry("250x80")
    loader_win.resizable(False, False)
    loader_win.grab_set()  # chặn tương tác với cửa sổ chính
    loader_win.protocol("WM_DELETE_WINDOW", lambda: None)  # chặn tắt thủ công

    tk.Label(loader_win, text="Đang xử lý, vui lòng chờ...").pack(pady=10)
    pb = ttk.Progressbar(loader_win, mode='indeterminate')
    pb.pack(padx=20, fill='x')
    pb.start()

    return loader_win

#hàm gửi email
def send_email():
    # Xác nhận trước khi gửi
    confirm = messagebox.askyesno(
        title="Xác nhận",
        message="Bạn có chắc chắn muốn gửi email thông báo bảng lương không?"
    )
    if not confirm:
        return

    # tạo popup
    loader_window = show_loader_popup()

    #Tạo hàm xử lý logic trong thread
    def run_task():
        email = username_entry.get()
        password = password_entry.get()
        email_from = email_from_entry.get()
        folder_path = folder_path_var.get()
        file_bytes = file_bytes_var.get()

        if not email or not password or not email_from or not file_bytes or not folder_path:
            messagebox.showerror("Lỗi", "Vui lòng điền đầy đủ thông tin.")
            loader_window.destroy()
            return

        try:
            #gửi email
            bytes_result, month, year = send_salary_notification(
                mailuser=email, 
                mailpass=password, 
                mailfrom=email_from,
                folder_path=folder_path, 
                file_bytes=file_bytes)
            if bytes_result is None:
                return
        
            # Lưu kết quả vào Excel
            save_path = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[("Excel files", "*.xlsx")],
                title="Lưu file",
                initialfile=f"file_luong_da_gui {month}.{year}.xlsx"
            )
            if save_path:
                with open(save_path, "wb") as f:
                    f.write(bytes_result)

            # Thông báo
            messagebox.showinfo("Thành công", "Email đã được gửi thành công!")
            logger.info("Đã gửi  thành công toàn bộ email trong danh sách.")   
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể gửi email. Vui lòng thông báo với quản trị viên.")
            logger.error(f"Lỗi khi gửi email: {e}")
        finally:
            #xóa popup
            loader_window.destroy()

    #chạy thread
    threading.Thread(target=run_task, daemon=True).start()

#mở filedialog và đọc file
def browse_and_read_file():
    filepath = filedialog.askopenfilename(filetypes=[("Excel files", "*.xlsx *.xls")])
    if filepath:
        with open(filepath, "rb") as f:
            filebytes = f.read()

        # Cập nhật giao diện: chỉ hiển thị tên file
        filename = os.path.basename(filepath)
        file_name_var.set(filename)
        file_bytes_var.set(filebytes)

#chọn folder lưu excel
def selecting_folder():
    folder_selected = filedialog.askdirectory(title='Chọn thư mục lưu mẫu PDF')
    user_home = os.path.expanduser("~")
    try:
        relative_path = os.path.relpath(folder_selected, user_home)
    except ValueError:
        relative_path = folder_selected

    short_path_var.set(relative_path)    
    folder_path_var.set(folder_selected)

#bật tắt hiện mật khẩu
show_password = False
def toggle_password_visibility():
    global show_password
    if show_password:
        password_entry.config(show="*")
        toggle_button.config(text="👁")
        show_password = False
    else:
        password_entry.config(show="")
        toggle_button.config(text="🙈")
        show_password = True

#tự động điền
def set_autofill():
    appconfig_result = read_appconfig()
    if( appconfig_result):
        email_from_entry.insert(0, appconfig_result.email_from)
        username_entry.insert(0, appconfig_result.username)
        password_entry.insert(0, appconfig_result.password)

        short_path_var.set(appconfig_result.folder_save_pdf)
        folder_path_var.set(appconfig_result.folder_save_pdf)

# Khung trung tâm để căn giữa
frame = tk.Frame(root)
frame.place(relx=0.5, rely=0.5, anchor="center")

# Layout
padding = {'padx': 10, 'pady': 5}

# Email gửi
tk.Label(frame, text="Email gửi*:").grid(row=0, column=0, sticky="e", **padding)
email_from_entry = tk.Entry(frame, width=40)
email_from_entry.grid(row=0, column=1, **padding)

# Tài khoản
tk.Label(frame, text="Tài khoản*:").grid(row=1, column=0, sticky="e", **padding)
username_entry = tk.Entry(frame, width=40)
username_entry.grid(row=1, column=1, **padding)

# Mật khẩu
tk.Label(frame, text="Mật khẩu*:").grid(row=2, column=0, sticky="e", **padding)
password_entry = tk.Entry(frame, show="*", width=35)
password_entry.grid(row=2, column=1, sticky="w", padx=(10, 0), pady=5)

# Nút con mắt để ẩn/hiện mật khẩu
toggle_button = tk.Button(frame, text="👁", command=toggle_password_visibility, relief="flat")
toggle_button.grid(row=2, column=1, sticky="e", padx=(0, 10))

# File Excel
tk.Label(frame, text="File Excel*:").grid(row=3, column=0, sticky="e", **padding)
tk.Entry(frame, textvariable=file_name_var, width=30, state="readonly").grid(row=3, column=1, sticky="w", padx=(10,0))
tk.Button(frame, text="Chọn...", command=browse_and_read_file, bg="#87CEFA").grid(row=3, column=1, sticky="e", padx=(0,10))

# foler lưu mẫu pdf
tk.Label(frame, text="Lưu PDF vào*:").grid(row=4, column=0, sticky="e", **padding)
tk.Entry(frame, textvariable=short_path_var, width=30, state="readonly").grid(row=4, column=1, sticky="w", padx=(10,0))
tk.Button(frame, text="Chọn...", command=selecting_folder, bg="#87CEFA").grid(row=4, column=1, sticky="e", padx=(0,10))

# Gửi Email
tk.Button(frame, text="Gửi Email", command=send_email, bg="#87CEFA", width=15).grid(row=5, column=0, columnspan=2, pady=20)

#auto fill
set_autofill()

root.mainloop()

