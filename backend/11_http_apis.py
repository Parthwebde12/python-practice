"""11 - HTTP Requests & REST APIs (install: pip install httpx)."""

import httpx

# Common HTTP methods: GET (read), POST (create), PUT/PATCH (update), DELETE
# Always set a timeout so your app never hangs forever.
BASE_URL = "https://jsonplaceholder.typicode.com"

try:
    with httpx.Client(base_url=BASE_URL, timeout=5.0) as client:
        # GET example
        get_res = client.get("/todos/1")
        get_res.raise_for_status()
        print("GET /todos/1 ->", get_res.status_code, get_res.json())

        # POST example
        post_res = client.post("/todos", json={"title": "Learn httpx", "completed": False})
        post_res.raise_for_status()
        print("POST /todos  ->", post_res.status_code, post_res.json())
except httpx.TimeoutException:
    print("Request timed out!")
except httpx.HTTPStatusError as err:
    print(f"Server returned error {err.response.status_code}")
except httpx.HTTPError as err:
    print("Network error:", err)
