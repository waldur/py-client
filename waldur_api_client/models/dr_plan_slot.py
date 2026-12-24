from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dr_gate_position_enum import DRGatePositionEnum

T = TypeVar("T", bound="DRPlanSlot")


@_attrs_define
class DRPlanSlot:
    """
    Attributes:
        position (DRGatePositionEnum):
        level (Union[None, int]): before-level: the boot level.
        after_key (Union[None, str]): The key of the step the slot follows; null at the start.
        label (str):
    """

    position: DRGatePositionEnum
    level: Union[None, int]
    after_key: Union[None, str]
    label: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        position = self.position.value

        level: Union[None, int]
        level = self.level

        after_key: Union[None, str]
        after_key = self.after_key

        label = self.label

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "position": position,
                "level": level,
                "after_key": after_key,
                "label": label,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        position = DRGatePositionEnum(d.pop("position"))

        def _parse_level(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        level = _parse_level(d.pop("level"))

        def _parse_after_key(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        after_key = _parse_after_key(d.pop("after_key"))

        label = d.pop("label")

        dr_plan_slot = cls(
            position=position,
            level=level,
            after_key=after_key,
            label=label,
        )

        dr_plan_slot.additional_properties = d
        return dr_plan_slot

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
