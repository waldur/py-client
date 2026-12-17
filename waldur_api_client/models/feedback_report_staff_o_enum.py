from enum import Enum


class FeedbackReportStaffOEnum(str, Enum):
    ASSIGNEE_FULL_NAME = "assignee_full_name"
    BACKEND_VERSION = "backend_version"
    CLOSED_AT = "closed_at"
    COLLECTOR_NAME = "collector_name"
    CREATED = "created"
    ROUTE_NAME = "route_name"
    SENTIMENT = "sentiment"
    STATE = "state"
    USER_FULL_NAME = "user_full_name"
    VALUE_0 = "-assignee_full_name"
    VALUE_1 = "-backend_version"
    VALUE_2 = "-closed_at"
    VALUE_3 = "-collector_name"
    VALUE_4 = "-created"
    VALUE_5 = "-route_name"
    VALUE_6 = "-sentiment"
    VALUE_7 = "-state"
    VALUE_8 = "-user_full_name"

    def __str__(self) -> str:
        return str(self.value)
