from time import monotonic


class Cache:
    _users: dict[int, float]

    _INVALIDATE_AFTER = 300

    def __init__(self) -> None:
        self._users = {}

    def is_connected(self, user_id: int) -> bool:
        expires_at = self._users.get(user_id)
        if expires_at is None:
            return False

        if monotonic() >= expires_at:
            self._users.pop(user_id, None)
            return False

        return True

    def mark_connected(self, user_id: int) -> None:
        self._users[user_id] = monotonic() + self._INVALIDATE_AFTER

    def invalidate(self, user_id: int) -> None:
        self._users.pop(user_id, None)


cache = Cache()
