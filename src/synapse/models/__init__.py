from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    """Declarative base for all models."""
    pass

# Import all models here so Base.metadata sees all tables
from synapse.models.user import User

# Optional: export for convenience
__all__ = ["Base", "User"]