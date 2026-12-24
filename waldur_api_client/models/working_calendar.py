from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="WorkingCalendar")


@_attrs_define
class WorkingCalendar:
    """
    Attributes:
        count_working_days (bool):
        timezone (str):
        weekend_days (list[int]):
        holiday_country (str):
        holiday_subdivision (str):
    """

    count_working_days: bool
    timezone: str
    weekend_days: list[int]
    holiday_country: str
    holiday_subdivision: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count_working_days = self.count_working_days

        timezone = self.timezone

        weekend_days = self.weekend_days

        holiday_country = self.holiday_country

        holiday_subdivision = self.holiday_subdivision

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "count_working_days": count_working_days,
                "timezone": timezone,
                "weekend_days": weekend_days,
                "holiday_country": holiday_country,
                "holiday_subdivision": holiday_subdivision,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        count_working_days = d.pop("count_working_days")

        timezone = d.pop("timezone")

        weekend_days = cast(list[int], d.pop("weekend_days"))

        holiday_country = d.pop("holiday_country")

        holiday_subdivision = d.pop("holiday_subdivision")

        working_calendar = cls(
            count_working_days=count_working_days,
            timezone=timezone,
            weekend_days=weekend_days,
            holiday_country=holiday_country,
            holiday_subdivision=holiday_subdivision,
        )

        working_calendar.additional_properties = d
        return working_calendar

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
