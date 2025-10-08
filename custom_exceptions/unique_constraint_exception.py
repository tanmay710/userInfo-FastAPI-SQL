from fastapi import FastAPI,HTTPException,Depends,status,Request
from fastapi.responses import JSONResponse


class UniqueConstraintViolation(HTTPException):
    def __init__(self,details : list[str]):
        super().__init__(status_code= status.HTTP_409_CONFLICT,detail= details)


