from pydantic import BaseModel

class Player(BaseModel):
    uuid: str
    username: str
    balance: float

class MoneyChange(BaseModel):
    amount: float
