from fastapi import APIRouter, HTTPException, Depends
from passlib.context import CryptContext
from datetime import timedelta
from app.config import get_settings
from app.response import ResponseModel
import time
from app.crud.mongo_crud import crud
from app.crud.mongo_crud import test_crud

settings = get_settings()
test_router = APIRouter(prefix="/test", tags=["test"])


@test_router.post("/{collection_name}/")
def insert_dummy_data(collection_name: str, id: int):
    try:
        # data = crud.get_items(collection_name, id)
        start_total = time.time()
        data = crud.insert_dummy_data(collection_name, id)
        print(f"data: {data}")
        exec_time = time.time() - start_total
        print(f"exec_time: {exec_time:.4f} seconds")
        return ResponseModel.success(data=data)
    except Exception as e:
        return ResponseModel.error(message=str(e), code=500)
    

@test_router.post("/async/{collection_name}/")
async def async_insert_dummy_data(collection_name: str, id: int):
    try:
        # data = crud.get_items(collection_name, id)
        start_total = time.time()
        data = await crud.insert_dummy_data(collection_name, id)
        print(f"data: {data}")
        exec_time = time.time() - start_total
        print(f"exec_time: {exec_time:.4f} seconds")
        return ResponseModel.success(data=data)
    except Exception as e:
        return ResponseModel.error(message=str(e), code=500)



