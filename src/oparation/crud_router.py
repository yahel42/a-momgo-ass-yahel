from fastapi import APIRouter
from src.oparation.create_db import create_db
from src.oparation.det_db import get_deployment_by_id

router = APIRouter(prefix="/deployments", tags=["deployments"])


@router.post("/")
def create_db_router(db_name: str, username: str):
    return create_db(db_name, username)


@router.get("/:{deployment_id}")
def get_deployment_by_id_router(deployment_id: int):
    return get_deployment_by_id(deployment_id)

