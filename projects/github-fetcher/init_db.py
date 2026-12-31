from database import Base, engine
from models import GitHubUser  # noqa: F401 - ensures model is registered on Base.metadata


def init_db() -> None:
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")


if __name__ == "__main__":
    init_db()
