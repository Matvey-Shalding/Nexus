from app.config import settings
from cryptography.fernet import Fernet
from services.encrypt.encrypt import EncryptService


class FernetEncryptService(EncryptService):
    fernet: Fernet

    def __init__(self) -> None:
        self.fernet = Fernet(settings.FERNET_KEY)

    def encrypt(self, key: str) -> str:
        return self.fernet.encrypt(key.encode("utf-8")).decode("utf-8")

    def decrypt(self, token: str) -> str:
        return self.fernet.decrypt(token.encode("utf-8")).decode("utf-8")
