from supabase import create_client
from .config import SUPABASE_KEY, SUPABASE_URL , DATABASE_URL

# Create Supabase client instance
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# Optional: Function to get client (for dependency injection)
def get_supabase():
    """Returns the Supabase client instance"""
    return supabase

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker  # ← ADD THIS IMPORT
from .config import DATABASE_URL  # ← ADD THIS IMPORT




engine = create_engine(DATABASE_URL)


Base = declarative_base()



