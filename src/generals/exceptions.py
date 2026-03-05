class NotValidObjException(Exception):
    def __init__(self, objtype: str, reason: str):
        super().__init__(f"{objtype} is not valid. {reason}")
