from sqlmodel import Field , SQLModel

class Cellphone(SQLModel, table=True):
    empid: int | None = Field(default=None, primary_key=True)
    name: str
    brand: str
    processor: str
    price: str
    version: int | None = None

class Branch(SQLModel, table=True):
    empid: int | None = Field(default=None, primary_key=True)
    Branchname: str
    location: str
    manager: str
    rate: int | None = None

class Supplier(SQLModel, table=True):
    empid: int | None = Field(default=None, primary_key=True)
    name: str
    location: str
    brand: str
    phonename: str
    stock: int | None = None

