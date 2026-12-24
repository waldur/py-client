from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ServiceLine")


@_attrs_define
class ServiceLine:
    """
    Attributes:
        type_ (str):
        name (str):
        measured_unit (str):
        billing_type (str):
        charge (str):
        quantity (str):
        cost (str):
    """

    type_: str
    name: str
    measured_unit: str
    billing_type: str
    charge: str
    quantity: str
    cost: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        name = self.name

        measured_unit = self.measured_unit

        billing_type = self.billing_type

        charge = self.charge

        quantity = self.quantity

        cost = self.cost

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "name": name,
                "measured_unit": measured_unit,
                "billing_type": billing_type,
                "charge": charge,
                "quantity": quantity,
                "cost": cost,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type")

        name = d.pop("name")

        measured_unit = d.pop("measured_unit")

        billing_type = d.pop("billing_type")

        charge = d.pop("charge")

        quantity = d.pop("quantity")

        cost = d.pop("cost")

        service_line = cls(
            type_=type_,
            name=name,
            measured_unit=measured_unit,
            billing_type=billing_type,
            charge=charge,
            quantity=quantity,
            cost=cost,
        )

        service_line.additional_properties = d
        return service_line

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
