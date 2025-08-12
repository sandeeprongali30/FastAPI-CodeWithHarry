from datetime import datetime
from pydantic import BaseModel

class User(BaseModel):
    id: int
    name: str = "John Doe"
    signup_ts: datetime | None = None
    friends: list[int] = []

external_data = {
    "id": 123,
    "name": "Sandeep Best Rongali",
    "signup_ts": datetime.now(),
    "friends": [1, 2, 3]
}

user = User(**external_data)
print(user)
print(user.id)