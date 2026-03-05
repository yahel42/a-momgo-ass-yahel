from datetime import datetime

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
