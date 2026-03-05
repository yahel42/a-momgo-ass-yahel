import json

from fastapi import APIRouter

from src.generals.exceptions import NotValidObjException
from src.oparation.create_db import create_db

router = APIRouter(prefix="/deployments", tags=["deployments"])


@router.post("/")
def create_db_router(db_name: str, username: str):
    return create_db(db_name, username)



