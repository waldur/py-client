from enum import Enum


class MyNotificationSectionEnum(str, Enum):
    BOOKING = "booking"
    CORE = "core"
    FEEDBACK = "feedback"
    INVOICES = "invoices"
    MARKETPLACE = "marketplace"
    MARKETPLACE_POLICY = "marketplace_policy"
    MARKETPLACE_REMOTE = "marketplace_remote"
    MATRIX_CHAT = "matrix_chat"
    ONBOARDING = "onboarding"
    OPENPORTAL = "openportal"
    POLICY_NOTIFICATIONS = "policy_notifications"
    PROPOSAL = "proposal"
    STRUCTURE = "structure"
    SUPPORT = "support"
    USERS = "users"
    USER_ACTIONS = "user_actions"

    def __str__(self) -> str:
        return str(self.value)
