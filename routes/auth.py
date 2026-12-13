from fastapi import APIRouter, Depends, HTTPException
from db.schema.user import RegisterModel, LoginModel
from security.authHandlers import AuthHandler
from security.hashHelpers import HashHelper

authRouter = APIRouter()

registered_users: dict[str, dict] = {}

@authRouter.post("/register")
async def register_user(registerDetails: RegisterModel):
    # Here you would typically add logic to register the user, such as saving to a database
    # For demonstration purposes, we'll just return the user data
    registered_users.append(registerDetails)
    return {"message": "User registered successfully", "user": registerDetails}
   

@authRouter.post("/login")
async def login_user(loginDetails: LoginModel):
    # Here you would typically add logic to authenticate the user, such as checking credentials in a database
    # For demonstration purposes, we'll just return a success message
    logged_in_users.append(loginDetails)
    return {"message": "User logged in successfully", "user": loginDetails}

# @authRouter.get("/user/profile")
# async def get_user_profile():
  