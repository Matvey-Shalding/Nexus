from enum import Enum


class PRIORITY(Enum):
    HIGH = 3
    MEDIUM = 2
    LOW = 1
    DEFAULT = 0


PRIORITY_LABELS: dict[int, str] = {3: "High", 2: "Medium", 1: "Low", 0: "Default"}
