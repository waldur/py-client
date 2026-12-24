from enum import Enum


class FeedbackReportStaffOEnum(str, Enum):
    ASSIGNEE_FULL_NAME = "assignee_full_name"
    BACKEND_ID = "backend_id"
    BACKEND_VERSION = "backend_version"
    CLOSED_AT = "closed_at"
    COLLECTOR_NAME = "collector_name"
    CREATED = "created"
    ROUTE_NAME = "route_name"
    SENTIMENT = "sentiment"
    STATE = "state"
    USER_FULL_NAME = "user_full_name"
    VALUE_0 = "-assignee_full_name"
    VALUE_1 = "-backend_id"
    VALUE_2 = "-backend_version"
    VALUE_3 = "-closed_at"
    VALUE_4 = "-collector_name"
    VALUE_5 = "-created"
    VALUE_6 = "-route_name"
    VALUE_7 = "-sentiment"
    VALUE_8 = "-state"
    VALUE_9 = "-user_full_name"

    def __str__(self) -> str:
        return str(self.value)
