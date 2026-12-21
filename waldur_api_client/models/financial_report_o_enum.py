from enum import Enum


class FinancialReportOEnum(str, Enum):
    ABBREVIATION = "abbreviation"
    ACCOUNTING_START_DATE = "accounting_start_date"
    AGREEMENT_NUMBER = "agreement_number"
    CREATED = "created"
    ESTIMATED_COST = "estimated_cost"
    NAME = "name"
    NATIVE_NAME = "native_name"
    REGISTRATION_CODE = "registration_code"
    TOTAL_COST = "total_cost"
    VALUE_0 = "-abbreviation"
    VALUE_1 = "-accounting_start_date"
    VALUE_2 = "-agreement_number"
    VALUE_3 = "-created"
    VALUE_4 = "-estimated_cost"
    VALUE_5 = "-name"
    VALUE_6 = "-native_name"
    VALUE_7 = "-registration_code"
    VALUE_8 = "-total_cost"

    def __str__(self) -> str:
        return str(self.value)
