from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="DRGateReorderRequest")


@_attrs_define
class DRGateReorderRequest:
    """
    Attributes:
        environment (UUID):
        gates (list[UUID]): Every gate of the infosystem, in the order wanted.
    """

    environment: UUID
    gates: list[UUID]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        environment = str(self.environment)

        gates = []
        for gates_item_data in self.gates:
            gates_item = str(gates_item_data)
            gates.append(gates_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "environment": environment,
                "gates": gates,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        environment = UUID(d.pop("environment"))

        gates = []
        _gates = d.pop("gates")
        for gates_item_data in _gates:
            gates_item = UUID(gates_item_data)

            gates.append(gates_item)

        dr_gate_reorder_request = cls(
            environment=environment,
            gates=gates,
        )

        dr_gate_reorder_request.additional_properties = d
        return dr_gate_reorder_request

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
