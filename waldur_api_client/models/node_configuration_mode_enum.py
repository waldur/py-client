from enum import Enum


class NodeConfigurationModeEnum(str, Enum):
    NODE_GROUPS = "node_groups"
    WORKERS_PER_SITE = "workers_per_site"

    def __str__(self) -> str:
        return str(self.value)
