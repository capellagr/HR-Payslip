from dataclasses import dataclass

@dataclass
class AppConfigDTO:
    email_from:str
    username:str
    password:str
    encryption_key:str
    folder_save_pdf:str

@dataclass
class UserConfigDTO: 
    email_body:str