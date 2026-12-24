from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EstimateOneOffLine")


@_attrs_define
class EstimateOneOffLine:
    """
    Attributes:
        resource_name (str):
        component_type (str):
        billing_type (str):
        price (str):
    """

    resource_name: str
    component_type: str
    billing_type: str
    price: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        resource_name = self.resource_name

        component_type = self.component_type

        billing_type = self.billing_type

        price = self.price

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "resource_name": resource_name,
                "component_type": component_type,
                "billing_type": billing_type,
                "price": price,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        resource_name = d.pop("resource_name")

        component_type = d.pop("component_type")

        billing_type = d.pop("billing_type")

        price = d.pop("price")

        estimate_one_off_line = cls(
            resource_name=resource_name,
            component_type=component_type,
            billing_type=billing_type,
            price=price,
        )

        estimate_one_off_line.additional_properties = d
        return estimate_one_off_line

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
