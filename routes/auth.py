import uuid
import bcrypt
from fastapi import APIRouter, Depends, HTTPException
from models.user import User
from database.database import  get_db
from pydantics.user import UserCreate ,Login
import jwt
from dotenv import load_dotenv
import os

load_dotenv()
JWT_PASSOWORD_KEY =os.getenv("JWT_PASSOWORD_KEY")

router = APIRouter()

@router.post("/signup",status_code=201)
def signup_user(user_data: UserCreate,db=Depends(get_db)):
   user = db.query(User).filter(User.email == user_data.email).first()
   if user:
       raise HTTPException(400,"User already exists")
   
   hash_password = bcrypt.hashpw(user_data.password.encode(),bcrypt.gensalt())
   user = User(id= str(uuid.uuid4()),name=user_data.username,email=user_data.email,password=hash_password)
   db.add(user)
   db.commit()
   db.refresh(user)

   return user

@router.post("/login")
def login(user_data:Login,db =Depends(get_db)):
    user = db.query(User).filter(User.email == user_data.email).first()

    if not user:
        raise  HTTPException(400,"User not Exists")
    
    is_correct = bcrypt.checkpw(user_data.password.encode(),user.password)
    
    if not is_correct:
        raise HTTPException(400,"Incorrect credentials")
    
    token = jwt.encode({"id":user.id},JWT_PASSOWORD_KEY)
    
    return {"token":token,"user":user}


        
      