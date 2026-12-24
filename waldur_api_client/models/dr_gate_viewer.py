from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="DRGateViewer")


@_attrs_define
class DRGateViewer:
    """
    Attributes:
        can_act (bool):
        secrets (list[str]): The secrets the caller may still confirm (secret gates).
        reason (str):
    """

    can_act: bool
    secrets: list[str]
    reason: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        can_act = self.can_act

        secrets = self.secrets

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "can_act": can_act,
                "secrets": secrets,
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        can_act = d.pop("can_act")

        secrets = cast(list[str], d.pop("secrets"))

        reason = d.pop("reason")

        dr_gate_viewer = cls(
            can_act=can_act,
            secrets=secrets,
            reason=reason,
        )

        dr_gate_viewer.additional_properties = d
        return dr_gate_viewer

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
