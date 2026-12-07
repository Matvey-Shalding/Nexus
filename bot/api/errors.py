import httpx


def get_error_detail(exc: httpx.HTTPStatusError) -> str | None:
    try:
        payload = exc.response.json()

    except (ValueError, httpx.ResponseNotRead):
        return None
    if isinstance(payload, dict):
        detail = payload.get("detail")
        return detail if isinstance(detail, str) else None
    return None


def is_unauthenticated_error(exc: httpx.HTTPStatusError) -> bool:
    status_code = exc.response.status_code
    detail = get_error_detail(exc)

    if status_code == 401:
        return detail != "Invalid bot id."

    if status_code == 404 and detail in {
        "Such telegram_account does not exist",
        "Telegram account is not connected.",
    }:
        return True

    return False
