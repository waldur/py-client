import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

if TYPE_CHECKING:
    from ..models.day_off import DayOff


T = TypeVar("T", bound="OrganisationDaysOff")


@_attrs_define
class OrganisationDaysOff:
    """
    Attributes:
        count_working_days (bool): Whether deadlines skip these days; when off they are listed all the same.
        timezone (str):
        start (datetime.date):
        end (datetime.date):
        days_off (list['DayOff']):
    """

    count_working_days: bool
    timezone: str
    start: datetime.date
    end: datetime.date
    days_off: list["DayOff"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count_working_days = self.count_working_days

        timezone = self.timezone

        start = self.start.isoformat()

        end = self.end.isoformat()

        days_off = []
        for days_off_item_data in self.days_off:
            days_off_item = days_off_item_data.to_dict()
            days_off.append(days_off_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "count_working_days": count_working_days,
                "timezone": timezone,
                "start": start,
                "end": end,
                "days_off": days_off,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.day_off import DayOff

        d = dict(src_dict)
        count_working_days = d.pop("count_working_days")

        timezone = d.pop("timezone")

        start = isoparse(d.pop("start")).date()

        end = isoparse(d.pop("end")).date()

        days_off = []
        _days_off = d.pop("days_off")
        for days_off_item_data in _days_off:
            days_off_item = DayOff.from_dict(days_off_item_data)

            days_off.append(days_off_item)

        organisation_days_off = cls(
            count_working_days=count_working_days,
            timezone=timezone,
            start=start,
            end=end,
            days_off=days_off,
        )

        organisation_days_off.additional_properties = d
        return organisation_days_off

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
