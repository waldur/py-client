from enum import Enum


class ReauthenticationActionEnum(str, Enum):
    CHANGE_EMAIL = "change_email"
    CHANGE_PASSWORD = "change_password"
    CREATE_PERSONAL_ACCESS_TOKEN = "create_personal_access_token"
    REGISTER_PASSKEY = "register_passkey"
    REVEAL_API_KEY = "reveal_api_key"
    REVEAL_INITIAL_PASSWORD = "reveal_initial_password"
    REVOKE_PASSKEY = "revoke_passkey"
    TOKEN_LIFETIME = "token_lifetime"
    WIDEN_PERSONAL_ACCESS_TOKEN_NETWORKS = "widen_personal_access_token_networks"

    def __str__(self) -> str:
        return str(self.value)
