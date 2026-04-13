import uvicorn
from database import Base, engine
from fastapi import FastAPI
from routes.user import route as user
from routes.login import route as login
from routes.application import route as application
from routes.role import route as role

app = FastAPI()
app.include_router(user)
app.include_router(login)
app.include_router(application)
app.include_router(role)

if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
