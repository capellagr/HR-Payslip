import Applications.log_writer as logger
from cryptography.fernet import Fernet

class PasswordHelper:
    _fernet = None

    @classmethod
    def generate_key(cls) -> str:
        """
        Sinh key mã hóa
        """
        key = Fernet.generate_key()
        return key.decode()
    
    # Tải khóa mã hóa từ appconfig.json
    @classmethod
    def _load_key(cls, encryption_key:str):
        if cls._fernet is None:
            key = encryption_key
            if not key:
                logger.error("ENCRYPTION_KEY không được tìm thấy trong cấu hình ứng dụng.")
                return
            #Khởi tạo Fernet với khóa mã hóa
            cls._fernet = Fernet(key.encode())

    # mã hóa mật khẩu
    @classmethod
    def encrypt_password(cls, password: str, encryption_key:str) -> str:
        # Tải khóa mã hóa
        cls._load_key(encryption_key)
        # Mã hóa mật khẩu
        token = cls._fernet.encrypt(password.encode())
        return token.decode()            

    # Giải mã mật khẩu
    @classmethod
    def decrypt_password(cls, token: str, encryption_key:str) -> str:
        cls._load_key(encryption_key)
        password = cls._fernet.decrypt(token.encode())
        return password.decode()