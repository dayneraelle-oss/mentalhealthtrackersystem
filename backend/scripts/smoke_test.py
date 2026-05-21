import json
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


BASE_URL = "http://127.0.0.1:8000"


def request(method: str, path: str, payload: dict | None = None) -> dict:
    body = None if payload is None else json.dumps(payload).encode("utf-8")
    req = Request(
        f"{BASE_URL}{path}",
        data=body,
        method=method,
        headers={"Content-Type": "application/json"},
    )
    with urlopen(req) as response:
        return json.loads(response.read().decode("utf-8"))


def main() -> int:
    try:
        health = request("GET", "/health")
        print("health:", health)

        mood = request(
            "POST",
            "/api/moods/",
            {
                "user_id": 1,
                "mood_level": "happy",
                "stress_level": 4,
                "notes": "Smoke test entry",
            },
        )
        mood_id = mood["id"]
        print("created mood:", mood)

        fetched = request("GET", f"/api/moods/{mood_id}")
        print("fetched mood:", fetched)

        deleted = request("DELETE", f"/api/moods/{mood_id}")
        print("deleted mood:", deleted)
        return 0
    except HTTPError as exc:
        print(f"HTTP error: {exc.code} {exc.reason}")
        return 1
    except URLError as exc:
        print(f"Connection error: {exc.reason}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
