from dataclasses import dataclass

@dataclass
class AppConfigDTO:
    email_from:str
    username:str
    folder_save_pdf:str
    email_body:str