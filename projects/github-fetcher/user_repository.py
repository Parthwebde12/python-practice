from sqlalchemy import select

from database import SessionLocal
from models import GitHubUser


def save_user(user_data: dict) -> str:
    with SessionLocal() as session:
        user = session.scalar(
            select(GitHubUser).where(
                GitHubUser.username == user_data["login"]
            )
        )

        if user is None:
            user = GitHubUser(
                username=user_data["login"],
                public_repos=user_data["public_repos"],
                followers=user_data["followers"],
                following=user_data["following"],
                profile_url=user_data["html_url"],
            )
            session.add(user)

        user.name = user_data.get("name")
        user.bio = user_data.get("bio")
        user.location = user_data.get("location")
        user.public_repos = user_data["public_repos"]
        user.followers = user_data["followers"]
        user.following = user_data["following"]
        user.profile_url = user_data["html_url"]

        session.commit()

        return user.username


def get_all_users() -> list[GitHubUser]:
    with SessionLocal() as session:
        users = session.scalars(select(GitHubUser)).all()
        return list(users)
