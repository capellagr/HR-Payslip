import logging
import tempfile
import os

temp_dir = tempfile.gettempdir()
log_folder = os.path.join(temp_dir, '_cpg_salary_dispatcher')
# Tạo thư mục nếu chưa tồn tại
os.makedirs(log_folder, exist_ok=True) 
log_file = os.path.join(log_folder, 'logs.txt')

# Tạo logger
logger = logging.getLogger('SalaryDispatcherLogger')
logger.setLevel(logging.DEBUG)  # Cho phép ghi tất cả các mức

# Format log
formatter = logging.Formatter('%(asctime)s %(levelname)s: %(message)s')

# File handler (ghi vào file, hỗ trợ UTF-8)
file_handler = logging.FileHandler(log_file, encoding='utf-8')
file_handler.setLevel(logging.DEBUG)
file_handler.setFormatter(formatter)

# Gắn các handler vào logger
logger.addHandler(file_handler)