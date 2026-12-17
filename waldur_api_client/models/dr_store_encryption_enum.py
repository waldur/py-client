from enum import Enum


class DRStoreEncryptionEnum(str, Enum):
    CLIENT_SIDE = "client-side"
    NONE = "none"
    SSE_KMS = "sse-kms"

    def __str__(self) -> str:
        return str(self.value)
