from time import monotonic


class Cache:
    _users: dict[int, float]

    _INVALIDATE_AFTER = 300

    def __init__(self) -> None:
        self._users = {}

    def is_connected(self, user_id: int):
        if self._users.get(user_id) is None:
            return False

        if self._users[user_id] > monotonic():
            self._users.pop(user_id)
            return False

        return True

    def mark_connected(self, user_id: int):
        self._users[user_id] = monotonic() + self._INVALIDATE_AFTER

    def invalidate(self, user_id: int):
        self._users.pop(user_id, None)


cache = Cache()
