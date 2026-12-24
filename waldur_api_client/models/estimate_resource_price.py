from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EstimateResourcePrice")


@_attrs_define
class EstimateResourcePrice:
    """
    Attributes:
        type_ (str):
        name (str):
        measured_unit (str):
        billing_type (str): fixed, usage, limit, one, few, or blank for a cost the plan no longer lists.
        unit_price (str): Price per measured unit and plan unit, on the plan the resource is on after the changes.
        current (str): Monthly cost of this component now.
        changed (str): Monthly cost after the changes.
        difference (str):
    """

    type_: str
    name: str
    measured_unit: str
    billing_type: str
    unit_price: str
    current: str
    changed: str
    difference: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        name = self.name

        measured_unit = self.measured_unit

        billing_type = self.billing_type

        unit_price = self.unit_price

        current = self.current

        changed = self.changed

        difference = self.difference

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "name": name,
                "measured_unit": measured_unit,
                "billing_type": billing_type,
                "unit_price": unit_price,
                "current": current,
                "changed": changed,
                "difference": difference,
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

        unit_price = d.pop("unit_price")

        current = d.pop("current")

        changed = d.pop("changed")

        difference = d.pop("difference")

        estimate_resource_price = cls(
            type_=type_,
            name=name,
            measured_unit=measured_unit,
            billing_type=billing_type,
            unit_price=unit_price,
            current=current,
            changed=changed,
            difference=difference,
        )

        estimate_resource_price.additional_properties = d
        return estimate_resource_price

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
