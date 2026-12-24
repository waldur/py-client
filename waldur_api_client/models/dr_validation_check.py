from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dr_check_verdict_enum import DRCheckVerdictEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="DRValidationCheck")


@_attrs_define
class DRValidationCheck:
    """
    Attributes:
        name (str):
        verdict (DRCheckVerdictEnum):
        mode_achieved (Union[Unset, str]):
    """

    name: str
    verdict: DRCheckVerdictEnum
    mode_achieved: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        verdict = self.verdict.value

        mode_achieved = self.mode_achieved

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "verdict": verdict,
            }
        )
        if mode_achieved is not UNSET:
            field_dict["modeAchieved"] = mode_achieved

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        verdict = DRCheckVerdictEnum(d.pop("verdict"))

        mode_achieved = d.pop("modeAchieved", UNSET)

        dr_validation_check = cls(
            name=name,
            verdict=verdict,
            mode_achieved=mode_achieved,
        )

        dr_validation_check.additional_properties = d
        return dr_validation_check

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
