from sqlalchemy import create_engine, MetaData, Enum, DateTime
from sqlalchemy import Sequence
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
import datetime
from src.postgres.status import Status
from src.postgres.status import Status

engine = create_engine("postgresql+psycopg2://postgres:postgres@localhost:5432/deployments")

metadata = MetaData()


class BaseTable(DeclarativeBase):
     pass


class Deployment(BaseTable):
    __tablename__ = "deployments"
    id: Mapped[int] = mapped_column(Sequence("id_seq", start=1), primary_key=True)
    db_name: Mapped[str]
    status: Mapped[Enum] = mapped_column(Enum(Status))
    user_name: Mapped[str]
    creation_time: Mapped[datetime.datetime] = mapped_column(DateTime)


BaseTable.metadata.create_all(engine)




