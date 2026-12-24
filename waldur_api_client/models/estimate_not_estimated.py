from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EstimateNotEstimated")


@_attrs_define
class EstimateNotEstimated:
    """
    Attributes:
        resource_uuid (str):
        resource_name (str):
        component_type (str):
        unit_price (str):
        reason (str):
    """

    resource_uuid: str
    resource_name: str
    component_type: str
    unit_price: str
    reason: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        resource_uuid = self.resource_uuid

        resource_name = self.resource_name

        component_type = self.component_type

        unit_price = self.unit_price

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "resource_uuid": resource_uuid,
                "resource_name": resource_name,
                "component_type": component_type,
                "unit_price": unit_price,
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        resource_uuid = d.pop("resource_uuid")

        resource_name = d.pop("resource_name")

        component_type = d.pop("component_type")

        unit_price = d.pop("unit_price")

        reason = d.pop("reason")

        estimate_not_estimated = cls(
            resource_uuid=resource_uuid,
            resource_name=resource_name,
            component_type=component_type,
            unit_price=unit_price,
            reason=reason,
        )

        estimate_not_estimated.additional_properties = d
        return estimate_not_estimated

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
