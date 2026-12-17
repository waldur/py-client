from enum import Enum


class DRCheckVerdictEnum(str, Enum):
    FAILED = "failed"
    INCONCLUSIVE = "inconclusive"
    PASSED = "passed"
    SKIPPED = "skipped"

    def __str__(self) -> str:
        return str(self.value)
