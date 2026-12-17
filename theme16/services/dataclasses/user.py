from services import dataclasses


@dataclasses
class UserDTO:
    name: str
    email: str