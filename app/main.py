# from fastapi import FastAPI, Depends, HTTPException, status
# from fastapi.security import OAuth2PasswordRequestForm
# from sqlalchemy.orm import Session
# from . import models, schemas, database, auth

# models.Base.metadata.create_all(bind=database.engine)
# app = FastAPI(title="FastAPI JWT Login Example")

# # Register
# @app.post("/register", response_model=schemas.UserOut)
# def register(user: schemas.UserCreate, db: Session = Depends(database.get_db)):
#     existing_user = db.query(models.User).filter(models.User.email == user.email).first()
#     if existing_user:
#         raise HTTPException(status_code=400, detail="Email already registered")

#     hashed_pw = auth.hash_password(user.password)
#     new_user = models.User(email=user.email, hashed_password=hashed_pw)
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
#     return new_user

# # Login
# @app.post("/login", response_model=schemas.Token)
# def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(database.get_db)):
#     user = db.query(models.User).filter(models.User.email == form_data.username).first()
#     if not user or not auth.verify_password(form_data.password, user.hashed_password):
#         raise HTTPException(status_code=401, detail="Invalid credentials")

#     access_token = auth.create_access_token(data={"sub": user.email})
#     return {"access_token": access_token, "token_type": "bearer"}

# # Protected route
# @app.get("/me", response_model=schemas.UserOut)
# def read_me(current_user: models.User = Depends(auth.get_current_user)):
#     return current_user

from fastapi import FastAPI
from typing import List
from .crud.mongo_crud import crud
from .response import ResponseModel
from app.auth.routes import router
from app.routers.async_routes import async_test_router
from app.routers.route_test import test_router
from app.database import *
import time

app = FastAPI(title="Sample Project")

# Lifespan events
@app.on_event("startup")
async def startup_event():
    await async_connect_to_mongo()

@app.on_event("shutdown")
async def shutdown_event():
    await async_close_mongo_connection()


@app.post("/items/{collection_name}")
def create_item(collection_name: str, item: dict):
    return {"id": crud.insert_item(collection_name, item)}

@app.get("/items/{collection_name}", response_model=ResponseModel)
def read_items(collection_name: str, limit: int = 100):
    try:
        data = crud.get_items(collection_name, limit)
        return ResponseModel.success(data=data)
    except Exception as e:
        return ResponseModel.error(message=str(e), code=500)
    

@app.get("/items/{collection_name}/{id}", response_model=ResponseModel)
def read_items(collection_name: str, id: int):
    try:
        data = crud.get_items(collection_name, id)
        return ResponseModel.success(data=data)
    except Exception as e:
        return ResponseModel.error(message=str(e), code=500)
    


app.include_router(router)
app.include_router(test_router)
app.include_router(async_test_router, prefix="/asynctest", tags=["atest"])