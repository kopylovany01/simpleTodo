import uvicorn
from fastapi import FastAPI
from sqlalchemy import Column, Integer, String, create_engine
from config import DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    description = Column(String)

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/tasks/")
async def create_task(name: str, description: str):
    db = SessionLocal()
    db_task = Task(name=name, description=description)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task


@app.get("/tasks/{task_id}")
async def read_task(task_id: int):
    db = SessionLocal()
    task = db.query(Task).filter(Task.id == task_id).first()
    return task


@app.put("/tasks/{task_id}")
async def update_item(task_id: int, name: str, description: str):
    db = SessionLocal()
    db_task = db.query(Task).filter(Task.id == task_id).first()
    db_task.name = name
    db_task.description = description
    db.commit()
    return db_task


@app.delete("/tasks/{task_id}")
async def delete_task(task_id: int):
    db = SessionLocal()
    db_task = db.query(Task).filter(Task.id == task_id).first()
    db.delete(db_task)
    db.commit()
    return {"message": "Task deleted successfully!"}

if __name__ == "__main__":
    uvicorn.run(app)
