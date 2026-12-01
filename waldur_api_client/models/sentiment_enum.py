from enum import Enum


class SentimentEnum(str, Enum):
    IDEA = "idea"
    NEGATIVE = "negative"
    POSITIVE = "positive"

    def __str__(self) -> str:
        return str(self.value)
