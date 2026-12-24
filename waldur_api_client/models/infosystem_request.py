from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="InfosystemRequest")


@_attrs_define
class InfosystemRequest:
    """
    Attributes:
        name (str):
        customer (UUID):
        description (Union[Unset, str]):
        external_ref (Union[Unset, str]): Identifier in an external register, such as RIHA.
    """

    name: str
    customer: UUID
    description: Union[Unset, str] = UNSET
    external_ref: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        customer = str(self.customer)

        description = self.description

        external_ref = self.external_ref

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "customer": customer,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if external_ref is not UNSET:
            field_dict["external_ref"] = external_ref

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        customer = UUID(d.pop("customer"))

        description = d.pop("description", UNSET)

        external_ref = d.pop("external_ref", UNSET)

        infosystem_request = cls(
            name=name,
            customer=customer,
            description=description,
            external_ref=external_ref,
        )

        infosystem_request.additional_properties = d
        return infosystem_request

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
