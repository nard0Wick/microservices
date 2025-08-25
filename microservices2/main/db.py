from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from models import Base

url = URL.create(
    drivername="postgresql+psycopg2",
    username="postgres",
    password="password",
    host="localhost",
    port="5432",
    database="flask_db"
)
engine = create_engine(url)

def init_db():
    Base.metadata.create_all(engine)

