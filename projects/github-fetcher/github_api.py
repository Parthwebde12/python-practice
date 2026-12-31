import logging
import requests


logger = logging.getLogger(__name__)

BASE_URL = "https://api.github.com/users"


class GitHubFetcherError(Exception):
    """Base application error for github-fetcher."""


class ValidationError(GitHubFetcherError):
    """Raised when user input or parameters are invalid."""


class GitHubAPIError(GitHubFetcherError):
    """Base error for GitHub API failures."""

    def __init__(self, message: str, status_code: int | None = None):
        super().__init__(message)
        self.status_code = status_code


class UserNotFoundError(GitHubAPIError):
    """Raised when a GitHub username does not exist (404)."""


class RateLimitError(GitHubAPIError):
    """Raised when the GitHub API rate limit is exceeded or access is denied (403)."""


class NetworkError(GitHubAPIError):
    """Raised on timeouts or network connection failures."""


def _validate_username(username: str) -> str:
    cleaned = username.strip()
    if not cleaned:
        raise ValidationError("Username cannot be empty.")
    return cleaned


def _request_json(url: str, params: dict | None = None) -> dict | list:
    logger.info("Requesting %s with params=%s", url, params)
    response = None

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.Timeout as exc:
        logger.error("Request timed out for %s", url)
        raise NetworkError("GitHub API request timed out.") from exc

    except requests.exceptions.HTTPError as exc:
        status_code = response.status_code if response is not None else None
        logger.warning("HTTP error %s for %s", status_code, url)

        if status_code == 404:
            raise UserNotFoundError("GitHub username not found.", status_code=404) from exc

        if status_code == 403:
            raise RateLimitError(
                "GitHub API rate limit exceeded or access denied.",
                status_code=403,
            ) from exc

        raise GitHubAPIError(
            f"GitHub API error: {status_code}",
            status_code=status_code,
        ) from exc

    except requests.exceptions.RequestException as exc:
        logger.error("Network error for %s: %s", url, exc)
        raise NetworkError("Unable to connect to GitHub API.") from exc


def get_user_repos_count(user_data: dict) -> int:
    return user_data["public_repos"]


def get_github_user(username: str) -> dict:
    cleaned_username = _validate_username(username)
    url = f"{BASE_URL}/{cleaned_username}"
    data = _request_json(url)
    logger.info("Fetched profile for user '%s'", cleaned_username)
    return data


fetch_github_user = get_github_user


def get_user_repos(username: str, limit: int = 5) -> list[dict]:
    cleaned_username = _validate_username(username)

    if not isinstance(limit, int) or isinstance(limit, bool) or not (1 <= limit <= 100):
        raise ValidationError("Repository limit must be an integer between 1 and 100.")

    url = f"{BASE_URL}/{cleaned_username}/repos"
    params = {
        "sort": "updated",
        "direction": "desc",
        "per_page": limit,
    }
    repos = _request_json(url, params=params)
    logger.info("Fetched %d repositories for user '%s'", len(repos), cleaned_username)
    return repos
