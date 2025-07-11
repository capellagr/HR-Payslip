import tkinter as tk
from tkinter import filedialog, messagebox
import os
from Controllers.salary_dispatch_controller import send_salary_notification

#Khơi tạo giao diện
root = tk.Tk()
root.title("Gửi email thông báo bảng lương")
root.geometry("400x200")
root.resizable(False, False)

# Biến lưu dữ liệu
file_name_var = tk.StringVar()
file_bytes_var = tk.Variable()

def send_email():
    email = email_entry.get()
    password = password_entry.get()
    file_bytes = file_bytes_var.get()

    if not email or not password or not file_bytes:
        messagebox.showerror("Lỗi", "Vui lòng điền đầy đủ thông tin.")
        return

    try:
        bytes_result = send_salary_notification(mailuser=email, mailpass=password, file_bytes=file_bytes)

         # Lưu kết quả vào Excel
        save_path = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel files", "*.xlsx")],
            title="Lưu file"
        )
        if save_path:
            with open(save_path, "wb") as f:
                f.write(bytes_result)

        # Thông báo
        messagebox.showinfo("Thành công", "Email đã được gửi thành công!")
    except Exception as e:
        messagebox.showerror("Lỗi", f"Không thể gửi email: {str(e)}")

def browse_and_read_file():
    filepath = filedialog.askopenfilename(filetypes=[("Excel files", "*.xlsx *.xls")])
    if filepath:
        with open(filepath, "rb") as f:
            filebytes = f.read()

        # Cập nhật giao diện: chỉ hiển thị tên file
        filename = os.path.basename(filepath)
        file_name_var.set(filename)
        file_bytes_var.set(filebytes)


# Khung trung tâm để căn giữa
frame = tk.Frame(root)
frame.place(relx=0.5, rely=0.5, anchor="center")

# Layout
padding = {'padx': 10, 'pady': 5}

# Email
tk.Label(frame, text="Email*:").grid(row=0, column=0, sticky="e", **padding)
email_entry = tk.Entry(frame, width=40)
email_entry.grid(row=0, column=1, **padding)

# Mật khẩu
tk.Label(frame, text="Mật khẩu*:").grid(row=1, column=0, sticky="e", **padding)
password_entry = tk.Entry(frame, show="*", width=40)
password_entry.grid(row=1, column=1, **padding)

# File Excel
tk.Label(frame, text="File Excel*:").grid(row=2, column=0, sticky="e", **padding)
tk.Entry(frame, textvariable=file_name_var, width=30, state="readonly").grid(row=2, column=1, sticky="w", padx=(10,0))
tk.Button(frame, text="Duyệt...", command=browse_and_read_file, bg="#87CEFA").grid(row=2, column=1, sticky="e", padx=(0,10))

# Gửi Email
tk.Button(frame, text="Gửi Email", command=send_email, bg="#87CEFA", width=20).grid(row=4, column=0, columnspan=2, pady=20)

root.mainloop()

