from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine, engine
from dotenv import load_dotenv
import os
load_dotenv()

dbUrl= os.getenv('dbUrl')
engine=create_engine(dbUrl)

SessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)
