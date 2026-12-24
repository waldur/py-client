from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PatchedCustomerOrderAutoApprovalRequest")


@_attrs_define
class PatchedCustomerOrderAutoApprovalRequest:
    """
    Attributes:
        customer (Union[Unset, str]):
        monthly_cost_limit (Union[Unset, str]): Orders whose estimated monthly cost is at most this are approved on the
            consumer side. Termination orders count as costing nothing, so every termination is approved while the rule is
            enabled.
        enabled (Union[Unset, bool]):
    """

    customer: Union[Unset, str] = UNSET
    monthly_cost_limit: Union[Unset, str] = UNSET
    enabled: Union[Unset, bool] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        customer = self.customer

        monthly_cost_limit = self.monthly_cost_limit

        enabled = self.enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if customer is not UNSET:
            field_dict["customer"] = customer
        if monthly_cost_limit is not UNSET:
            field_dict["monthly_cost_limit"] = monthly_cost_limit
        if enabled is not UNSET:
            field_dict["enabled"] = enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        customer = d.pop("customer", UNSET)

        monthly_cost_limit = d.pop("monthly_cost_limit", UNSET)

        enabled = d.pop("enabled", UNSET)

        patched_customer_order_auto_approval_request = cls(
            customer=customer,
            monthly_cost_limit=monthly_cost_limit,
            enabled=enabled,
        )

        patched_customer_order_auto_approval_request.additional_properties = d
        return patched_customer_order_auto_approval_request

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
