from enum import Enum


class ApplicantVisibilityTimingEnum(str, Enum):
    AT_RESULTS_PUBLICATION = "at_results_publication"
    ON_COMPLETION = "on_completion"

    def __str__(self) -> str:
        return str(self.value)
