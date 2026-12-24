from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dr_gate_kind_enum import DRGateKindEnum
from ..models.dr_gate_position_enum import DRGatePositionEnum
from ..models.dr_gate_run_state_enum import DRGateRunStateEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="DRCommandGate")


@_attrs_define
class DRCommandGate:
    """
    Attributes:
        id (str):
        position (DRGatePositionEnum):
        kind (DRGateKindEnum):
        state (DRGateRunStateEnum):
        cleared_at (Union[None, str]):
        level (Union[Unset, int]): before-level only: the boot level.
    """

    id: str
    position: DRGatePositionEnum
    kind: DRGateKindEnum
    state: DRGateRunStateEnum
    cleared_at: Union[None, str]
    level: Union[Unset, int] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        position = self.position.value

        kind = self.kind.value

        state = self.state.value

        cleared_at: Union[None, str]
        cleared_at = self.cleared_at

        level = self.level

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "position": position,
                "kind": kind,
                "state": state,
                "clearedAt": cleared_at,
            }
        )
        if level is not UNSET:
            field_dict["level"] = level

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        position = DRGatePositionEnum(d.pop("position"))

        kind = DRGateKindEnum(d.pop("kind"))

        state = DRGateRunStateEnum(d.pop("state"))

        def _parse_cleared_at(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        cleared_at = _parse_cleared_at(d.pop("clearedAt"))

        level = d.pop("level", UNSET)

        dr_command_gate = cls(
            id=id,
            position=position,
            kind=kind,
            state=state,
            cleared_at=cleared_at,
            level=level,
        )

        dr_command_gate.additional_properties = d
        return dr_command_gate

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
