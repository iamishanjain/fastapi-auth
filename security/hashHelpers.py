from bcrypt import checkPw, hashPw, gensalt

class HashHelper(object):
    @staticmethod
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        return checkPw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))

    @staticmethod
    def hash_password(plain_password: str) -> str:
        salt = gensalt()    ## by default it takes 12 rounds of hashing.
        hashed_password = hashPw(plain_password.encode('utf-8'), salt)
        return hashed_password.decode('utf-8')