from datetime import datetime
from sqlalchemy import select
from sqlalchemy.orm import Session
from src.postgres import Status, engine, Deployment


def create_db_in_postgres(deployment_name: str, username: str) -> int:
    with Session(engine) as session:
        deployment = Deployment(
            db_name=deployment_name,
            status=Status.CREATED,
            user_name=username,
            creation_time=datetime.now()
        )

        session.add(deployment)
        session.commit()
        return deployment.id


def get_deployment_from_db(deployment_id: int):
    with Session(engine) as session:
        stmt = select(Deployment).where(Deployment.id == deployment_id)
        result = session.execute(stmt).scalars().one().__dict__
        result.pop("user_name")
        return result

