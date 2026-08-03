from fastapi import APIRouter, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi import Depends

from models.user import UserRegister, UserLogin
from services.auth_service import auth_service
from utils.security import decode_access_token

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

security = HTTPBearer()


# ==========================
# Register
# ==========================

@router.post("/register")
def register(user: UserRegister):

    try:
        return auth_service.register(user)

    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


# ==========================
# Login
# ==========================

@router.post("/login")
def login(user: UserLogin):

    try:
        return auth_service.login(
            user.email,
            user.password
        )

    except Exception as e:
        raise HTTPException(
            status_code=401,
            detail=str(e)
        )


# ==========================
# Current User
# ==========================

@router.get("/me")
def get_current_user(

    credentials: HTTPAuthorizationCredentials = Depends(security)

):

    token = credentials.credentials

    payload = decode_access_token(token)

    if payload is None:

        raise HTTPException(
            status_code=401,
            detail="Invalid Token"
        )

    user = auth_service.get_user(
        payload["sub"]
    )

    if user is None:

        raise HTTPException(
            status_code=404,
            detail="User Not Found"
        )

    return user