from enum import Enum


class RoleType(str, Enum):
    CALL = "call"
    CALL_ORGANIZER = "call_organizer"
    CUSTOMER = "customer"
    GLOBAL = "global"
    INFOSYSTEM = "infosystem"
    OFFERING = "offering"
    PROJECT = "project"
    PROPOSAL = "proposal"
    RESOURCE = "resource"
    RESOURCE_PROJECT = "resource_project"
    ROUND = "round"
    SERVICE_PROVIDER = "service_provider"

    def __str__(self) -> str:
        return str(self.value)
