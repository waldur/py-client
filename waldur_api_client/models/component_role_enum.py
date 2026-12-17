from enum import Enum


class ComponentRoleEnum(str, Enum):
    ACCESS = "access"
    APPLICATION = "application"
    CACHE = "cache"
    DATABASE = "database"
    LOAD_BALANCER = "load-balancer"
    MONITORING = "monitoring"
    OTHER = "other"
    QUEUE = "queue"
    WEB = "web"

    def __str__(self) -> str:
        return str(self.value)
