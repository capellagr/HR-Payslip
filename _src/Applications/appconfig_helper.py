import os
import tempfile
from Applications.log_writer import logger
import json
from dataclasses import asdict
from Models.appconfig_dto import AppConfigDTO, UserConfigDTO

#lấy path appconfig.json
def get_appconfig_path()-> str:
    temp_dir = tempfile.gettempdir()
    appconfig_path = os.path.join(temp_dir, '_cpg_salary_dispatcher', 'appconfig.json')
    
    # Trả về đường dẫn tuyệt đối tới appconfig.json
    logger.error(f"Đường dẫn appconfig: {appconfig_path}")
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
    return AppConfigDTO(**data)

#đọc từ file userconfig.json
def read_userconfig(basepath: str) -> UserConfigDTO:
    userconfig_path = get_userconfig_path(basepath)

    #kiểm tra file có tồn tại không
    if(not os.path.exists(userconfig_path)):
        return None
    
    with open(userconfig_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    return UserConfigDTO(**data)

#ghi dữ liệu vào file appconfig.json
def wirte_appconfig(config: AppConfigDTO) -> str:
    appconfig_path = get_appconfig_path()
    #kiểm tra nếu file config chưa tồn tại mới ghi
    try:
        if(not os.path.exists(appconfig_path)):
            with open(appconfig_path, 'w', encoding='utf-8') as f:
                json.dump(asdict(config), f, indent=4, ensure_ascii=False)
        else:
            old_appconfig = read_appconfig()
            #so sánh giữa 2 cấu hình
            if(config != old_appconfig):
                with open(appconfig_path, 'w', encoding='utf-8') as f:
                    json.dump(asdict(config), f, indent=4, ensure_ascii=False)
        logger.error(f"Đã ghi cấu hình vào appconfig: {appconfig_path}")            
        return ""
    except Exception as e:
        logger.error(f"Lỗi ghi appconfig:{e}")
        return str(e)
    
#ghi dữ liệu vào file userconfig.json
def wirte_userconfig(basepath: str,config: UserConfigDTO) -> str:
    userconfig_path = get_userconfig_path(basepath)
    #kiểm tra nếu file config chưa tồn tại mới ghi
    try:
        if(not os.path.exists(userconfig_path)):
            with open(userconfig_path, 'w', encoding='utf-8') as f:
                json.dump(asdict(config), f, indent=4, ensure_ascii=False)
        else:
            old_appconfig = read_userconfig(basepath)
            #so sánh giữa 2 cấu hình
            if(config != old_appconfig):
                with open(userconfig_path, 'w', encoding='utf-8') as f:
                    json.dump(asdict(config), f, indent=4, ensure_ascii=False)
                    
        return ""
    except Exception as e:
        logger.exception(f"Lỗi ghi userconfig: {e}")
        return str(e)  
