from enum import Enum


class DRFailureLimitEnum(str, Enum):
    CORES = "cores"
    FLOATING_IPS = "floating-ips"
    GIGABYTES = "gigabytes"
    INSTANCES = "instances"
    KEY_PAIRS = "key-pairs"
    NETWORKS = "networks"
    PORTS = "ports"
    RAM = "ram"
    ROUTERS = "routers"
    SECURITY_GROUPS = "security-groups"
    SECURITY_GROUP_RULES = "security-group-rules"
    SNAPSHOTS = "snapshots"
    SUBNETS = "subnets"
    VOLUMES = "volumes"

    def __str__(self) -> str:
        return str(self.value)
