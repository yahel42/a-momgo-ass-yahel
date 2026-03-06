import json

from src.postgres.postgres_crud import get_deployment_from_db


def get_deployment_by_id(deployment_id: int):
    return get_deployment_from_db(deployment_id)
