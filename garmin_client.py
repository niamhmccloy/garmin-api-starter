import json, os, time
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv()
BASE = "https://personal.connectapi.garmin.com"
TOKEN_URL = f"{BASE}/personalapitoken-service/personal-api/personal-api-key/token"
CACHE = Path(".cache/token.json")


def _extract_token(resp: requests.Response) -> str:
    """Garmin may return the token as JSON or as plain text."""
    try:
        body = resp.json()
    except ValueError:
        return resp.text.strip().strip('"')
    if isinstance(body, dict):
        for field in ("access_token", "accessToken", "token"):
            if body.get(field):
                return body[field]
        raise RuntimeError(f"No token in response. Fields returned: {list(body)}")
    return str(body).strip()


def get_token() -> str:
    """Return a valid access token, reusing the cached one for up to 23 hours."""
    if CACHE.exists():
        cached = json.loads(CACHE.read_text())
        if cached["expires_at"] > time.time():
            return cached["token"]

    key = os.environ["GARMIN_API_KEY"]
    resp = requests.post(TOKEN_URL, headers={"Authorization": f"ApiKey {key}"}, timeout=30)
    resp.raise_for_status()
    token = _extract_token(resp)
    if not token:
        raise RuntimeError("Garmin returned an empty token.")

    CACHE.parent.mkdir(exist_ok=True)
    CACHE.write_text(json.dumps({"token": token, "expires_at": time.time() + 23 * 3600}))
    return token


def get(path: str, **params):
    """GET a Garmin endpoint with the current token."""
    resp = requests.get(f"{BASE}{path}", params=params,
                        headers={"Authorization": f"Bearer {get_token()}"}, timeout=60)
    resp.raise_for_status()
    return resp.json()


if __name__ == "__main__":
    token = get_token()
    print(f"Token OK (length {len(token)})")
