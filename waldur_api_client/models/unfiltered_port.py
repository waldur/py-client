from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="UnfilteredPort")


@_attrs_define
class UnfilteredPort:
    """
    Attributes:
        component (str): Name of the component.
        instance (str):
        port (str):
        ips (list[str]):
    """

    component: str
    instance: str
    port: str
    ips: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        component = self.component

        instance = self.instance

        port = self.port

        ips = self.ips

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "component": component,
                "instance": instance,
                "port": port,
                "ips": ips,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        component = d.pop("component")

        instance = d.pop("instance")

        port = d.pop("port")

        ips = cast(list[str], d.pop("ips"))

        unfiltered_port = cls(
            component=component,
            instance=instance,
            port=port,
            ips=ips,
        )

        unfiltered_port.additional_properties = d
        return unfiltered_port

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
