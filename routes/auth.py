from fastapi import APIRouter, Depends, HTTPException
from db.database import get_db
from db.schema.user import RegisterModel, LoginModel, UserReturnModel
from security.authHandlers import AuthHandler
from security.hashHelpers import HashHelper
from models import models

authRouter = APIRouter()


@authRouter.post("/register")
async def register_user(registerDetails: RegisterModel, db: Session = Depends(get_db)):
    # Here you would typically add logic to register the user, such as saving to a database
    # For demonstration purposes, we'll just return the user data
    existing_user = db.query(models.UserModel).filter(models.UserModel.username == registerDetails.username).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")
    hashed_password = HashHelper.hash_password(registerDetails.password)
    new_user = models.UserModel(
        username=registerDetails.username,
        email=registerDetails.email,
        password=hashed_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message": "User registered successfully", "user": new_user}
   

@authRouter.post("/login")
async def login_user(loginDetails: LoginModel, db: Session = Depends(get_db)):
    # Here you would typically add logic to authenticate the user, such as checking credentials in a database
    # For demonstration purposes, we'll just return a success message

    check_user = db.query(models.UserModel).filter(models.UserModel.username == loginDetails.username).first()
    if not check_user:
        raise HTTPException(status_code=400, detail="Invalid username")
    if not HashHelper.verify_password(loginDetails.password, check_user.password):
        raise HTTPException(status_code=400, detail="Invalid password")

    token_data = {"sub": check_user.username, "role": check_user.role}
    access_token = AuthHandler.create_access_token(token_data)

    return {"message": "User logged in successfully", "user": loginDetails, "access_token": access_token}

@authRouter.get("/user/profile")
async def get_user_profile(profileDetails: UserReturnModel, db: Session = Depends(get_db)):
    # Here you would typically add logic to retrieve the user's profile from a database
    # For demonstration purposes, we'll just return a success message
    check_user = db.query(models.UserModel).filter(models.UserModel.username == profileDetails.username).first()
    if not check_user:
        raise HTTPException(status_code=400, detail="User not found")
    verify_access_token = AuthHandler.decode_token(profileDetails.token)
    if verify_access_token["sub"] != check_user.username:
        raise HTTPException(status_code=401, detail="Invalid token")
    if verify_access_token["role"] != check_user.role:
        raise HTTPException(status_code=403, detail="Unauthorized access")
    return {"message": "User profile retrieved successfully", "user": check_user}
  