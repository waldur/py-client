from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OpenStackFloatingIPRequest")


@_attrs_define
class OpenStackFloatingIPRequest:
    """
    Attributes:
        router (Union[None, Unset, str]): Optional router to use for external network detection
        dns_name (Union[Unset, str]): Host label Neutron publishes the address under, in the zone named dns_domain. Set
            when the floating IP is created.
        dns_domain (Union[Unset, str]): Designate zone, with its trailing dot, in which Neutron publishes dns_name. Set
            when the floating IP is created.
    """

    router: Union[None, Unset, str] = UNSET
    dns_name: Union[Unset, str] = UNSET
    dns_domain: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        router: Union[None, Unset, str]
        if isinstance(self.router, Unset):
            router = UNSET
        else:
            router = self.router

        dns_name = self.dns_name

        dns_domain = self.dns_domain

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if router is not UNSET:
            field_dict["router"] = router
        if dns_name is not UNSET:
            field_dict["dns_name"] = dns_name
        if dns_domain is not UNSET:
            field_dict["dns_domain"] = dns_domain

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_router(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        router = _parse_router(d.pop("router", UNSET))

        dns_name = d.pop("dns_name", UNSET)

        dns_domain = d.pop("dns_domain", UNSET)

        open_stack_floating_ip_request = cls(
            router=router,
            dns_name=dns_name,
            dns_domain=dns_domain,
        )

        open_stack_floating_ip_request.additional_properties = d
        return open_stack_floating_ip_request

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
