from passlib.context import CryptContext
from jose import jwt
from datetime import datetime,timedelta
from fastapi import HTTPException

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)
def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(
    plain_password: str,
    hashed_password: str
):
    return pwd_context.verify(
        plain_password,
        hashed_password
    )
SECRET_KEY='mysecretkey123'
ALGORITHM='HS256'
ACCESS_TOKEN_EXPIRE_MINUTES=30
def create_access_token(data: dict):
    to_encode = data.copy()

    expire = datetime.utcnow() + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )
    return encoded_jwt
def verify_access_token(token: str):

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        user_id = payload.get("user_id")

        if user_id is None:

            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )

        return payload

    except Exception:

        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

def get_user_id_from_header(
    authorization: str
):

    parts = authorization.split()

    if len(parts) != 2:

        raise HTTPException(
            status_code=401,
            detail="Invalid authorization header"
        )

    if parts[0] != "Bearer":

        raise HTTPException(
            status_code=401,
            detail="Invalid authorization header"
        )

    token = parts[1]

    payload = verify_access_token(
        token
    )

    user_id = payload.get(
        "user_id"
    )

    return user_id