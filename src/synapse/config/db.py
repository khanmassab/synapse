from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.exc import OperationalError

from synapse.config.config import settings

# create db engine
engine = create_async_engine(
    settings.postgres_url,
    echo=False
)

# create 

async def ping_db() -> None:
    try:
        async with engine.connect() as conn:
            print("Database connection successful!")
            return True
            
    except OperationalError as e:
        print(f"Database connection failed: {e}")
        return False
