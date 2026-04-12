import uvicorn
from database import Base, engine, get_db
from fastapi import Depends, FastAPI
from models import User
from sqlalchemy.orm import Session

app = FastAPI()


@app.get("/")
def test(db: Session = Depends(get_db)):

    user = User(email="teste@email.com", password="123")
    # insert
    db.add(user)
    db.commit()
    db.refresh(user)

    print("User criado:", user.id, user.email)

    db.close()


if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    uvicorn.run(app, host="0.0.0.0", port=8000)
