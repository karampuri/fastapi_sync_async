from fastapi import APIRouter, HTTPException, Depends
from passlib.context import CryptContext
from datetime import timedelta
from app.auth.jwt_handler import create_access_token
from app.config import get_settings
from app.response import ResponseModel

settings = get_settings()
router = APIRouter(prefix="/auth", tags=["Auth"])
# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# # Temporary user store
# users = {
#     "admin": {"password": pwd_context.hash("admin1"), "role": "admin"},
#     "checker": {"password": pwd_context.hash("checker1"), "role": "checker"},
# }

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_users():
    return {
        # "admin": {"password": pwd_context.hash("admin1"), "role": "admin"},
        "admin": {"password": "admin1", "role": "admin"},
        # "checker": {"password": pwd_context.hash("checker1"), "role": "checker"},
        "checker": {"password": "ch1", "role": "checker"},
    }
@router.post("/login")
def login(username: str, password: str):
    print(f"username: {username}")
    users = get_users()
    print(f"users: {users}")
    # return ResponseModel.success(data="Success")
    user = users.get(username)
    # if not user or not pwd_context.verify(password, user["password"]):
    if not user or not password:
        raise HTTPException(status_code=400, detail="Invalid credentials")

    token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    token = create_access_token({"sub": username, "role": user["role"]}, token_expires)
    return ResponseModel.success(data={"access_token": token, "token_type": "bearer"})


from datetime import datetime, timedelta
from jose import jwt, JWTError
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from typing import Optional
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/token")

@router.post("/verify/{token}")
# def verify_user(token: str = Depends(oauth2_scheme)):
def verify_user(token: str):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        print(f"token: {token}")
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        sub: Optional[str] = payload.get("sub")
        if sub is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    print(f"payload: {payload}")
    # Here we assume `sub` is the user email. If you used id, use get_user_by_id.
    # user = get_user_by_email(sub)
    user = get_users()
    if user is None:
        raise credentials_exception
    # convert _id to str for easier usage
    # user["id"] = str(user["_id"])
    return user