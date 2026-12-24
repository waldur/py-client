from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="S3ObjectLock")


@_attrs_define
class S3ObjectLock:
    """
    Attributes:
        enabled (bool):
        mode (str):
        days (Union[None, int]):
        years (Union[None, int]):
    """

    enabled: bool
    mode: str
    days: Union[None, int]
    years: Union[None, int]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        mode = self.mode

        days: Union[None, int]
        days = self.days

        years: Union[None, int]
        years = self.years

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "enabled": enabled,
                "mode": mode,
                "days": days,
                "years": years,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled")

        mode = d.pop("mode")

        def _parse_days(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        days = _parse_days(d.pop("days"))

        def _parse_years(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        years = _parse_years(d.pop("years"))

        s3_object_lock = cls(
            enabled=enabled,
            mode=mode,
            days=days,
            years=years,
        )

        s3_object_lock.additional_properties = d
        return s3_object_lock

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
