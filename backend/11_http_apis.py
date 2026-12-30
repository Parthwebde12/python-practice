"""11 - HTTP Requests & REST APIs (install: pip install httpx)."""

import httpx

url = "https://jsonplaceholder.typicode.com/todos/1"

try:
    with httpx.Client(timeout=5.0) as client:
        res = client.get(url)
        res.raise_for_status()
        print("Response:", res.json())
except httpx.HTTPError as err:
    print("Request failed:", err)
