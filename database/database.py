from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine


BATASE_URL = "postgresql://postgres:1234@localhost/spotify"
engine = create_engine(BATASE_URL)

SessionaLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionaLocal()
    try:
        yield db
    finally:
        db.close()


