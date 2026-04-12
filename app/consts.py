from os import environ

from dotenv import load_dotenv

load_dotenv(override=True)

ENVIROMENT = environ.get("ENVIROMENT")
if ENVIROMENT == "production":
    DATABASE_URL = environ.get("PROD_DATABASE_URL")
else:
    DATABASE_URL = environ.get("DEV_DATABASE_URL")


SECRET_KEY = environ.get("SECRET_KEY")
ALGORITHM = environ.get("ALGORITHM")
EXPIRE = int(environ.get("EXPIRE"))
