import sys
import os
import json
from dataclasses import asdict
from Models.appconfig_dto import AppConfigDTO

#lấy path appconfig.json
def get_appconfig_path()-> str:
#lấy đường dẫn thư mục chứa file exe hoặc file py giao diện
    if(getattr(sys, 'frozen', False)):
        base_path = os.path.dirname(sys.executable)
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))

    appconfig_path = os.path.join(base_path, 'appconfig.json')
    return appconfig_path

#đọc từ file appconfig.json
def read_appconfig() -> AppConfigDTO:
    appconfig_path = get_appconfig_path()

    #kiểm tra file có tồn tại không
    if(not os.path.exists(appconfig_path)):
        return None
    
    with open(appconfig_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    return AppConfigDTO(**data)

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
                    
        return ""
    except Exception as e:
        print(f"Error: {e}")
        return str(e)
