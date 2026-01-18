from dotenv import load_dotenv
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(
    DATABASE_URL, 
    pool_size=5,        # Same as default ✓
    max_overflow=10,    # Same as default ✓  
    pool_recycle=3600,  # DIFFERENT! Default is -1 (never recycle) here recycle every 1 hr
    pool_pre_ping=True  # DIFFERENT! Default is False, check pool before using it 
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)