from enum import Enum


class BasisEnum(str, Enum):
    DEFAULT = "default"
    DESCRIPTOR = "descriptor"
    MEASURED_BACKUP = "measured-backup"
    MEASURED_VALIDATION = "measured-validation"

    def __str__(self) -> str:
        return str(self.value)
