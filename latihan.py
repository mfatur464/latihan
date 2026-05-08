from abc import ABC, abstractmethod
import hashlib


# =====================================
# ABSTRACT CLASS
# =====================================

class HashAlgorithm(ABC):

    @abstractmethod
    def hash(self, text: str) -> str:
        pass


# =====================================
# SUBCLASSES (SUBTYPING)
# =====================================

class MD5Hash(HashAlgorithm):

    def hash(self, text: str) -> str:
        return hashlib.md5(text.encode()).hexdigest()


class SHA1Hash(HashAlgorithm):

    def hash(self, text: str) -> str:
        return hashlib.sha1(text.encode()).hexdigest()


class SHA256Hash(HashAlgorithm):

    def hash(self, text: str) -> str:
        return hashlib.sha256(text.encode()).hexdigest()


class SHA512Hash(HashAlgorithm):

    def hash(self, text: str) -> str:
        return hashlib.sha512(text.encode()).hexdigest()


# =====================================
# HASH MANAGER
# =====================================

class HashManager:

    def __init__(self, algorithm: HashAlgorithm):
        self.algorithm = algorithm

    def set_algorithm(self, algorithm: HashAlgorithm) -> None:
        self.algorithm = algorithm

    def generate_hash(self, text: str) -> str:
        return self.algorithm.hash(text)


# =====================================
# MAIN PROGRAM
# =====================================

if __name__ == "__main__":

    text = "Belajar polymorphism"

    manager = HashManager(MD5Hash())
    print("MD5    :", manager.generate_hash(text))

    manager.set_algorithm(SHA1Hash())
    print("SHA1   :", manager.generate_hash(text))

    manager.set_algorithm(SHA256Hash())
    print("SHA256 :", manager.generate_hash(text))

    manager.set_algorithm(SHA512Hash())
    print("SHA512 :", manager.generate_hash(text))