from fastapi import APIRouter, HTTPException, Depends
from passlib.context import CryptContext
from datetime import timedelta
from app.config import get_settings
from app.response import ResponseModel
import time
from app.crud.mongo_crud import test_async_crud

settings = get_settings()
async_test_router = APIRouter()


@async_test_router.post("/async/get/{source}/")
async def get_sources(source: str):
    try:
        # data = crud.get_items(collection_name, id)
        start_total = time.time()
        data = await test_async_crud.get_source_data(source)
        print(f"data: {len(data)}")
        exec_time = time.time() - start_total
        print(f"exec_time: {exec_time:.4f} seconds")
        return ResponseModel.success(data=data)
    except Exception as e:
        return ResponseModel.error(message=str(e), code=500)

