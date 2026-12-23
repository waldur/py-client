from enum import Enum


class QuestionTypeEnum(str, Enum):
    BOOLEAN = "boolean"
    CONFIRMATION = "confirmation"
    COUNTRY = "country"
    DATE = "date"
    DATETIME = "datetime"
    EMAIL = "email"
    FILE = "file"
    INSTRUCTIONS = "instructions"
    LIKERT = "likert"
    MULTIPLE_FILES = "multiple_files"
    MULTI_SELECT = "multi_select"
    NUMBER = "number"
    PHONE_NUMBER = "phone_number"
    RATING = "rating"
    REPEATING_GROUP = "repeating_group"
    RICH_TEXT = "rich_text"
    SECTION = "section"
    SINGLE_SELECT = "single_select"
    TEXT_AREA = "text_area"
    TEXT_INPUT = "text_input"
    TITLE = "title"
    URL = "url"
    YEAR = "year"

    def __str__(self) -> str:
        return str(self.value)
