from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.offering_level_warning_code_enum import OfferingLevelWarningCodeEnum

T = TypeVar("T", bound="OfferingLevelWarning")


@_attrs_define
class OfferingLevelWarning:
    """
    Attributes:
        code (OfferingLevelWarningCodeEnum):
        count (int): Accounts waiting for a username, members left without an account, or disconnected integrations.
    """

    code: OfferingLevelWarningCodeEnum
    count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code.value

        count = self.count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
                "count": count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = OfferingLevelWarningCodeEnum(d.pop("code"))

        count = d.pop("count")

        offering_level_warning = cls(
            code=code,
            count=count,
        )

        offering_level_warning.additional_properties = d
        return offering_level_warning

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
