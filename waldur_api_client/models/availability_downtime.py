from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AvailabilityDowntime")


@_attrs_define
class AvailabilityDowntime:
    """
    Attributes:
        year_minutes (float):
        month_minutes (float):
    """

    year_minutes: float
    month_minutes: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        year_minutes = self.year_minutes

        month_minutes = self.month_minutes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "year_minutes": year_minutes,
                "month_minutes": month_minutes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        year_minutes = d.pop("year_minutes")

        month_minutes = d.pop("month_minutes")

        availability_downtime = cls(
            year_minutes=year_minutes,
            month_minutes=month_minutes,
        )

        availability_downtime.additional_properties = d
        return availability_downtime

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
