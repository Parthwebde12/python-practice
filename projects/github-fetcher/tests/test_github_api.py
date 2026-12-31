from github_api import fetch_github_user, get_user_repos_count


def test_get_user_repos_count():
    user = {
        "login": "octocat",
        "public_repos": 8,
    }

    result = get_user_repos_count(user)

    assert result == 8


def test_fetch_github_user(mocker):
    mock_response = mocker.Mock()
    mock_response.json.return_value = {
        "login": "octocat",
        "public_repos": 8,
    }
    mock_response.raise_for_status.return_value = None

    mocker.patch("github_api.requests.get", return_value=mock_response)

    result = fetch_github_user("octocat")

    assert result["login"] == "octocat"
    assert result["public_repos"] == 8
