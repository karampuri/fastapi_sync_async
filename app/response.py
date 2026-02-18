from pydantic import BaseModel
from typing import Any, Optional

class ResponseModel(BaseModel):
    status: str
    status_code: int
    message: str
    data: Optional[Any] = None

    @classmethod
    def success(cls, data=None, message="Data retreived successfully"):
        return cls(status="Success", status_code=200, message=message, data=data)

    @classmethod
    def error(cls, message="Error", code=400):
        return cls(status="Error", status_code=code, message=message)
