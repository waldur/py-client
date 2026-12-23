from enum import Enum


class ScriptRunModeEnum(str, Enum):
    DOCKER = "docker"
    K8S = "k8s"

    def __str__(self) -> str:
        return str(self.value)
