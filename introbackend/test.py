from fastapi import FastAPI
from sqlmodel import Session , select
from contextlib import asynccontextmanager
from database import create_db_and_tables, engine

from models import Cellphone, Branch, Supplier

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)



@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/cellphone/{id}")
async def read_employee(id):
    with Session(engine) as session:
        print(id,'--------------------------------------------------------------')
        emp = session.get(cellphone, id)
        return {"message": emp}
    

@app.post("/cellphone")
async def root(cellphone  : Cellphone):
    with Session(engine) as session:
        session.add(cellphone)
        session.commit()
        session.refresh(cellphone)

        return {"message": 'created'}


@app.get("/branch/{id}")
async def read_employee(id):
    with Session(engine) as session:
        print(id,'--------------------------------------------------------------')
        emp = session.get(branch, id)
        return {"message": emp}
    

@app.post("/branch")
async def root(branch  : Branch):
    with Session(engine) as session:
        session.add(branch)
        session.commit()
        session.refresh(branch)

        return {"message": 'created'}

@app.get("/supplier/{id}")
async def read_employee(id):
    with Session(engine) as session:
        print(id,'--------------------------------------------------------------')
        emp = session.get(supplier, id)
        return {"message": emp}
    

@app.post("/supplier")
async def root(supplier  : Supplier):
    with Session(engine) as session:
        session.add(supplier)
        session.commit()
        session.refresh(supplier)

        return {"message": 'created'}