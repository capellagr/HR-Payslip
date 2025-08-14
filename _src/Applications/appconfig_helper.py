import os
from tkinter import messagebox
import tempfile
from Applications.log_writer import logger
import json
from dataclasses import asdict
from dacite import from_dict
from Models.appconfig_dto import AppConfigDTO, UserConfigDTO
from Applications.password_helper import PasswordHelper
from Models.constants import verify_json_values

#lấy path appconfig.json
def get_appconfig_path()-> str:
    temp_dir = tempfile.gettempdir()
    appconfig_path = os.path.join(temp_dir, '_cpg_salary_dispatcher', 'appconfig.json')
    
    return appconfig_path

#lấy path userconfig.json
def get_userconfig_path(basepath: str)-> str:
    emailconfig_path = os.path.join(basepath, 'userconfig.json')
    return emailconfig_path

#đọc từ file appconfig.json
def read_appconfig() -> AppConfigDTO:
    appconfig_path = get_appconfig_path()

    #kiểm tra file có tồn tại không
    if(not os.path.exists(appconfig_path)):
        return None
    
    with open(appconfig_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if(not data):
        return None
    
    #Giải mã mật khẩu
    password = PasswordHelper.decrypt_password(data['password'], data['encryption_key'])
    data['password'] = password

    return AppConfigDTO(**data)

#đọc từ file userconfig.json
def read_userconfig(basepath: str) -> UserConfigDTO:
    userconfig_path = get_userconfig_path(basepath)

    #kiểm tra file có tồn tại không
    if(not os.path.exists(userconfig_path)):
        return None
    try:
        with open(userconfig_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        logger.error(f"Lỗi convert json: {str(e)}")

    #verify file cấu hình
    errors = verify_json_values(data)
    if len(errors) > 0:
        logger.error(f"Lỗi Verify cấu hình userconfig: {errors}")
        messagebox.showwarning("Cấu hình nguy hiểm", "File cấu hình userconfig.json chứa ký tự đặc biệt và từ khóa nguy hiểm. Vui lòng báo lại quản trị viên.")
        return None
    
    return from_dict(UserConfigDTO, data)

#ghi dữ liệu vào file appconfig.json
def write_appconfig(config: AppConfigDTO) -> str:
    appconfig_path = get_appconfig_path()
    #kiểm tra nếu file config chưa tồn tại mới ghi
    try:
        if(not os.path.exists(appconfig_path)):
            # Mã hóa mật khẩu trước khi ghi
            encryption_key = PasswordHelper.generate_key()
            config.encryption_key = encryption_key
            config.password = PasswordHelper.encrypt_password(config.password, encryption_key)
            
            with open(appconfig_path, 'w', encoding='utf-8') as f:
                json.dump(asdict(config), f, indent=4, ensure_ascii=False)
        else:
            old_appconfig = read_appconfig()
            #so sánh giữa 2 cấu hình
            if(config.email_from != old_appconfig.email_from or
               config.username != old_appconfig.username or
                config.password != old_appconfig.password or
               config.folder_save_pdf != old_appconfig.folder_save_pdf):
                # Mã hóa mật khẩu trước khi ghi
                config.password = PasswordHelper.encrypt_password(config.password, old_appconfig.encryption_key)

                with open(appconfig_path, 'w', encoding='utf-8') as f:
                    json.dump(asdict(config), f, indent=4, ensure_ascii=False)     
        return ""
    except Exception as e:
        logger.error(f"Lỗi ghi appconfig:{e}")
        return str(e)
    
#ghi dữ liệu vào file userconfig.json
def write_userconfig(basepath: str,config: UserConfigDTO) -> str:
    userconfig_path = get_userconfig_path(basepath)
    #kiểm tra nếu file config chưa tồn tại mới ghi
    try:
        if(not os.path.exists(userconfig_path)):
            with open(userconfig_path, 'w', encoding='utf-8') as f:
                json.dump(asdict(config), f, indent=4, ensure_ascii=False)
        return ""
    except Exception as e:
        logger.error(f"Lỗi ghi userconfig: {e}")
        return str(e)  
