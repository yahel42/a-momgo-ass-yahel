from src.generals.exceptions import NotValidObjException
from src.mongo.crud_in_mongo import create_db_in_mongo
from src.postgres.postgres_crud import create_db_in_postgres


def create_db(db_name: str, username: str):
    is_valid = validation(db_name, username)
    if is_valid is not None:
        raise NotValidObjException(is_valid[0], is_valid[1])
    create_db_in_mongo(db_name)
    return create_db_in_postgres(db_name, username)


def user_name_validation(username: str) -> str:
    charlist: list[str] = list(username)
    charlist.append('')
    for i in range(len(charlist)):
        if charlist[i].isdigit():
            if charlist[i + 1] != '':
                if not charlist[i + 1].isdigit():
                    return "There's digit between chars"
            elif len(charlist) == i:
                charlist[i + 1] = charlist[i]
                charlist[i] = '0'
                return ''.join(charlist)


def db_name_validation(db_name: str, username: str) -> str | None:
    if not db_name.startswith(username):
        return "DB Name doesn't start with username"


def validation(db_name: str, username: str) -> tuple[str, str]:
    is_valid = user_name_validation(username)
    if (is_valid is not None) and (is_valid.count(" ") > 0):
        return "User name", is_valid
    elif (is_valid is not None) and (is_valid.count(" ") == 0):
        username = is_valid
    is_valid = db_name_validation(db_name, username)
    if is_valid is not None:
        return "DB Name", is_valid
