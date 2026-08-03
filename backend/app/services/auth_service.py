from bson import ObjectId

from database.mongodb import db

from models.user import UserRegister
from utils.security import (
    hash_password,
    verify_password,
    create_access_token
)


class AuthService:

    def __init__(self):
        self.collection = db.users

    # ==========================
    # Register User
    # ==========================

    def register(self, user: UserRegister):

        existing_user = self.collection.find_one(
            {"email": user.email}
        )

        if existing_user:
            raise Exception("Email already registered")

        new_user = {
            "name": user.name,
            "email": user.email,
            "hashed_password": hash_password(
                user.password
            )
        }

        result = self.collection.insert_one(
            new_user
        )

        return {
            "message": "Registration Successful",
            "user_id": str(result.inserted_id)
        }

    # ==========================
    # Login User
    # ==========================

    def login(
        self,
        email: str,
        password: str
    ):

        user = self.collection.find_one(
            {"email": email}
        )

        if not user:
            raise Exception("Invalid Email")

        if not verify_password(
            password,
            user["hashed_password"]
        ):
            raise Exception("Invalid Password")

        token = create_access_token(
            {
                "sub": str(user["_id"]),
                "email": user["email"]
            }
        )

        return {

            "access_token": token,

            "token_type": "bearer",

            "user": {

                "id": str(user["_id"]),

                "name": user["name"],

                "email": user["email"]

            }

        }

    # ==========================
    # Get User
    # ==========================

    def get_user(
        self,
        user_id: str
    ):

        user = self.collection.find_one(
            {
                "_id": ObjectId(user_id)
            }
        )

        if not user:
            return None

        return {

            "id": str(user["_id"]),

            "name": user["name"],

            "email": user["email"]

        }


auth_service = AuthService()