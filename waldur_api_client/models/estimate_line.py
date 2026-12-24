from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EstimateLine")


@_attrs_define
class EstimateLine:
    """
    Attributes:
        resource_uuid (str):
        resource_name (str):
        component_type (str):
        billing_type (str):
        unit (str):
        is_discount (bool):
        current (str):
        changed (str):
        difference (str):
    """

    resource_uuid: str
    resource_name: str
    component_type: str
    billing_type: str
    unit: str
    is_discount: bool
    current: str
    changed: str
    difference: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        resource_uuid = self.resource_uuid

        resource_name = self.resource_name

        component_type = self.component_type

        billing_type = self.billing_type

        unit = self.unit

        is_discount = self.is_discount

        current = self.current

        changed = self.changed

        difference = self.difference

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "resource_uuid": resource_uuid,
                "resource_name": resource_name,
                "component_type": component_type,
                "billing_type": billing_type,
                "unit": unit,
                "is_discount": is_discount,
                "current": current,
                "changed": changed,
                "difference": difference,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        resource_uuid = d.pop("resource_uuid")

        resource_name = d.pop("resource_name")

        component_type = d.pop("component_type")

        billing_type = d.pop("billing_type")

        unit = d.pop("unit")

        is_discount = d.pop("is_discount")

        current = d.pop("current")

        changed = d.pop("changed")

        difference = d.pop("difference")

        estimate_line = cls(
            resource_uuid=resource_uuid,
            resource_name=resource_name,
            component_type=component_type,
            billing_type=billing_type,
            unit=unit,
            is_discount=is_discount,
            current=current,
            changed=changed,
            difference=difference,
        )

        estimate_line.additional_properties = d
        return estimate_line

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
