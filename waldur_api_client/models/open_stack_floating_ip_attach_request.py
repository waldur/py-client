from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OpenStackFloatingIPAttachRequest")


@_attrs_define
class OpenStackFloatingIPAttachRequest:
    """
    Attributes:
        port (str):
        fixed_ip_address (Union[Unset, str]): IPv4 address among the port's fixed IPs to map the floating IP to.
            Required when the port has more than one IPv4 fixed IP; defaults to the port's only IPv4 fixed IP otherwise.
        replace_existing (Union[Unset, bool]): If the target fixed IP already has a floating IP, detach that one first.
            The detached floating IP stays allocated in the tenant. If the attachment then fails, it is re-attached.
            Default: False.
    """

    port: str
    fixed_ip_address: Union[Unset, str] = UNSET
    replace_existing: Union[Unset, bool] = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        port = self.port

        fixed_ip_address = self.fixed_ip_address

        replace_existing = self.replace_existing

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "port": port,
            }
        )
        if fixed_ip_address is not UNSET:
            field_dict["fixed_ip_address"] = fixed_ip_address
        if replace_existing is not UNSET:
            field_dict["replace_existing"] = replace_existing

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        port = d.pop("port")

        fixed_ip_address = d.pop("fixed_ip_address", UNSET)

        replace_existing = d.pop("replace_existing", UNSET)

        open_stack_floating_ip_attach_request = cls(
            port=port,
            fixed_ip_address=fixed_ip_address,
            replace_existing=replace_existing,
        )

        open_stack_floating_ip_attach_request.additional_properties = d
        return open_stack_floating_ip_attach_request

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
