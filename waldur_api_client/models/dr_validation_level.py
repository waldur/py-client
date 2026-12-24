from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dr_check_verdict_enum import DRCheckVerdictEnum
from ..models.dr_validation_level_enum import DRValidationLevelEnum

if TYPE_CHECKING:
    from ..models.dr_validation_check import DRValidationCheck


T = TypeVar("T", bound="DRValidationLevel")


@_attrs_define
class DRValidationLevel:
    """
    Attributes:
        level (DRValidationLevelEnum):
        verdict (DRCheckVerdictEnum):
        seconds (Union[None, int]):
        checks (list['DRValidationCheck']):
    """

    level: DRValidationLevelEnum
    verdict: DRCheckVerdictEnum
    seconds: Union[None, int]
    checks: list["DRValidationCheck"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        level = self.level.value

        verdict = self.verdict.value

        seconds: Union[None, int]
        seconds = self.seconds

        checks = []
        for checks_item_data in self.checks:
            checks_item = checks_item_data.to_dict()
            checks.append(checks_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "level": level,
                "verdict": verdict,
                "seconds": seconds,
                "checks": checks,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.dr_validation_check import DRValidationCheck

        d = dict(src_dict)
        level = DRValidationLevelEnum(d.pop("level"))

        verdict = DRCheckVerdictEnum(d.pop("verdict"))

        def _parse_seconds(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        seconds = _parse_seconds(d.pop("seconds"))

        checks = []
        _checks = d.pop("checks")
        for checks_item_data in _checks:
            checks_item = DRValidationCheck.from_dict(checks_item_data)

            checks.append(checks_item)

        dr_validation_level = cls(
            level=level,
            verdict=verdict,
            seconds=seconds,
            checks=checks,
        )

        dr_validation_level.additional_properties = d
        return dr_validation_level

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
