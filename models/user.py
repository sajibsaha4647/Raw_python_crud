from dataclasses import dataclass

@dataclass
class User:
    id:int
    name:str
    email:str
    created_at: str = ""

    @classmethod
    def from_row(cls,row):
        return cls(id=row["id"],name=row["name"], email=row["email"], created_at=row["created_at"])