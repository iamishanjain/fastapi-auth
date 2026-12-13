from datetime import datetime, timedelta, timezone

import jwt
from config.config import settings

# JWT_SECRET = config("JWT_SECRET")
# JWT_ALGORITHM = config("JWT_ALGORITHM") 

class AuthHandler:
    @staticmethod
    def encode_token(user_id: str) -> str:
        payload = {
            "sub": user_id,
            "exp": datetime.now(timezone.utc)
            + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES),
        }
        return jwt.encode(
            payload,
            settings.JWT_SECRET,
            algorithm=settings.JWT_ALGORITHM,
        )

    @staticmethod
    def decode_token(token: str) -> dict:
        return jwt.decode(
            token,
            settings.JWT_SECRET,
            algorithms=[settings.JWT_ALGORITHM],
        )

    @staticmethod
    def create_access_token(user_id: str) -> str:
        return AuthHandler.encode_token(user_id)