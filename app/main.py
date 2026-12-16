from app.backend.models.currency import Base
from app.backend.db.session import engine


def main():
    """Create database tables and expose the application entry point."""
    Base.metadata.create_all(engine)


if __name__ == "__main__":
    main()
    