from abc import ABC, abstractmethod


class EncryptService(ABC):
    @abstractmethod
    def encrypt(self, key: str) -> str:
        pass

    @abstractmethod
    def decrypt(self, token: str) -> str:
        pass
