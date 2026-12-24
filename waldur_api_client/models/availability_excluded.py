from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.availability_exclusion_reason_enum import AvailabilityExclusionReasonEnum

T = TypeVar("T", bound="AvailabilityExcluded")


@_attrs_define
class AvailabilityExcluded:
    """
    Attributes:
        name (str):
        reason (AvailabilityExclusionReasonEnum):
    """

    name: str
    reason: AvailabilityExclusionReasonEnum
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        reason = self.reason.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        reason = AvailabilityExclusionReasonEnum(d.pop("reason"))

        availability_excluded = cls(
            name=name,
            reason=reason,
        )

        availability_excluded.additional_properties = d
        return availability_excluded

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
