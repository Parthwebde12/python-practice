import logging

from github_api import (
    GitHubAPIError,
    ValidationError,
    get_github_user,
    get_user_repos,
)


from user_repository import get_all_users, save_user

import logging_config
import logging

logger = logging.getLogger(__name__)

logger.info("GitHub Fetcher application started")


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)


def parse_repo_limit(raw_limit: str, default: int = 5) -> int:
    value = raw_limit.strip()
    if not value:
        return default
    if not value.isdigit():
        raise ValidationError("Number of repositories must be a positive integer.")
    limit = int(value)
    if not (1 <= limit <= 100):
        raise ValidationError("Number of repositories must be between 1 and 100.")
    return limit


def display_user(user: dict) -> None:
    print("\n========== GITHUB PROFILE ==========")
    print(f"Username: {user['login']}")
    print(f"Name: {user.get('name') or 'Not provided'}")
    print(f"Bio: {user.get('bio') or 'Not provided'}")
    print(f"Location: {user.get('location') or 'Not provided'}")

    print("\n========== STATISTICS ==========")
    print(f"Repositories: {user['public_repos']}")
    print(f"Followers: {user['followers']}")
    print(f"Following: {user['following']}")
    print(f"\nProfile: {user['html_url']}")


def display_repos(repos: list[dict]) -> None:
    print("\n========== RECENT REPOSITORIES ==========")
    if not repos:
        print("No public repositories found.")
        return

    for index, repo in enumerate(repos, start=1):
        language = repo.get("language") or "Not specified"
        updated_at = repo.get("updated_at", "Unknown")
        stars = repo.get("stargazers_count", 0)
        print(f"{index}. {repo['name']} ({language}) - ★ {stars} - Updated: {updated_at}")
        print(f"   {repo['html_url']}")


def main() -> None:
    username = input("Enter GitHub username: ").strip()
    raw_limit = input("How many repositories to fetch? (default 5): ")

    try:
        if not username:
            raise ValidationError("Username cannot be empty.")

        limit = parse_repo_limit(raw_limit, default=5)
        user = get_github_user(username)
        repos = get_user_repos(username, limit=limit)

        saved_username = save_user(user)
        logger.info("Saved profile for '%s' to database", saved_username)

        display_user(user)
        display_repos(repos)

        print(f"\nSaved profile for {saved_username}!")
        print("\nSaved GitHub users:")
        for saved_user in get_all_users():
            print(saved_user.username, saved_user.followers, saved_user.public_repos)

    except ValidationError as error:
        logger.warning("Validation error: %s", error)

    except GitHubAPIError as error:
        logger.error("API error: %s", error)

    except Exception as error:
        logger.exception("Unexpected application error: %s", error)


if __name__ == "__main__":
    main()