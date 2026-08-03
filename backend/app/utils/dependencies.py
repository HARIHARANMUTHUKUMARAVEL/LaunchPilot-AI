from bson import ObjectId

from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from database.mongodb import db
from utils.security import decode_access_token

security = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    token = credentials.credentials

    payload = decode_access_token(token)

    if payload is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid or Expired Token"
        )

    user = db.users.find_one(
        {
            "_id": ObjectId(payload["sub"])
        }
    )

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User Not Found"
        )

    user["_id"] = str(user["_id"])

    return user