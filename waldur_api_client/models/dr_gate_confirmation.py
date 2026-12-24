from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="DRGateConfirmation")


@_attrs_define
class DRGateConfirmation:
    """
    Attributes:
        secret_name (str):
        given (int):
        required (int):
        confirmed_by (list[str]):
    """

    secret_name: str
    given: int
    required: int
    confirmed_by: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        secret_name = self.secret_name

        given = self.given

        required = self.required

        confirmed_by = self.confirmed_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "secret_name": secret_name,
                "given": given,
                "required": required,
                "confirmed_by": confirmed_by,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        secret_name = d.pop("secret_name")

        given = d.pop("given")

        required = d.pop("required")

        confirmed_by = cast(list[str], d.pop("confirmed_by"))

        dr_gate_confirmation = cls(
            secret_name=secret_name,
            given=given,
            required=required,
            confirmed_by=confirmed_by,
        )

        dr_gate_confirmation.additional_properties = d
        return dr_gate_confirmation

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
