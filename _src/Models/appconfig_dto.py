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
    dear:str
    content:str
    guideline:str
    contact:str
    signature:str