from sqlalchemy.orm import sessionmaker  # ← ADD THIS IMPORT
from config.database import engine
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
