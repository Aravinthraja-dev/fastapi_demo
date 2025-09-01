from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import urllib.parse

username = "DBAdmin@1981"
password = urllib.parse.quote_plus("MbsMij@1234$$")
server = "MAXXCARE2\\MAXXSQL152024"
database = "MyNewDB"

DATABASE_URL = f"mssql+pyodbc://{username}:{password}@{server}/{database}?driver=ODBC+Driver+17+for+SQL+Server"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
    