from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="UsageUnit")


@_attrs_define
class UsageUnit:
    """
    Attributes:
        name (str): e.g. "NHR", "GPUHR" or "GBP"
        counts_per_unit (int): How many counts (the seconds of a Usage) make one unit: 3600 for a unit of time, 1000000
            for a currency.
    """

    name: str
    counts_per_unit: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        counts_per_unit = self.counts_per_unit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "counts_per_unit": counts_per_unit,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        counts_per_unit = d.pop("counts_per_unit")

        usage_unit = cls(
            name=name,
            counts_per_unit=counts_per_unit,
        )

        usage_unit.additional_properties = d
        return usage_unit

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
