import uvicorn
from database import Base, engine
from fastapi import FastAPI
from routes.user import route as user
from routes.login import route as login
from routes.application import route as application
from routes.role import route as role
from routes.app_user import route as app_user

app = FastAPI()
app.include_router(user)
app.include_router(login)
app.include_router(application)
app.include_router(role)
app.include_router(app_user)


@app.on_event("startup")
def create_tables():
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
