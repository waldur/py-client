from enum import Enum


class SurveyQuestionTypeEnum(str, Enum):
    BOOLEAN = "boolean"
    CONFIRMATION = "confirmation"
    COUNTRY = "country"
    DATE = "date"
    DATETIME = "datetime"
    EMAIL = "email"
    LIKERT = "likert"
    MULTI_SELECT = "multi_select"
    NUMBER = "number"
    PHONE_NUMBER = "phone_number"
    RATING = "rating"
    REPEATING_GROUP = "repeating_group"
    RICH_TEXT = "rich_text"
    SINGLE_SELECT = "single_select"
    TEXT_AREA = "text_area"
    TEXT_INPUT = "text_input"
    URL = "url"
    YEAR = "year"

    def __str__(self) -> str:
        return str(self.value)
