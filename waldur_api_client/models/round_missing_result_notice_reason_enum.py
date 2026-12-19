from enum import Enum


class RoundMissingResultNoticeReasonEnum(str, Enum):
    DECISION_HELD = "decision_held"
    DISABLED = "disabled"
    FAILED = "failed"
    NO_RECIPIENT = "no_recipient"
    NO_RULE = "no_rule"
    OPTED_OUT = "opted_out"

    def __str__(self) -> str:
        return str(self.value)
