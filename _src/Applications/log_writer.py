import logging
import tempfile
import os

temp_dir = tempfile.gettempdir()
log_folder = os.path.join(temp_dir, '_cpg_salary_dispatcher_logs')
# Tạo thư mục nếu chưa tồn tại
os.makedirs(log_folder, exist_ok=True) 
log_file = os.path.join(temp_dir, 'logs.txt')

logging.basicConfig(
    filename=log_file,
    level=logging.ERROR,
    format='%(asctime)s %(levelname)s: %(message)s'
)