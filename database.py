from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url = "postgresql://mansishukla:mansi%4012345@localhost:5432/tanishq"
engine = create_engine(db_url)
Session = sessionmaker(autocommit = False, autoflush = False, bind = engine)