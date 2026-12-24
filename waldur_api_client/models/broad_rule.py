from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="BroadRule")


@_attrs_define
class BroadRule:
    """
    Attributes:
        to_component (str): Name of the component.
        port (int):
        protocol (str):
        cidr (str):
        security_group (str):
        sources_count (int): How many other components the range admits.
        summarized (bool): True when the range admits too many components to suggest an edge from each: no edge is made
            from this rule. False when its edges are made, with low confidence.
    """

    to_component: str
    port: int
    protocol: str
    cidr: str
    security_group: str
    sources_count: int
    summarized: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        to_component = self.to_component

        port = self.port

        protocol = self.protocol

        cidr = self.cidr

        security_group = self.security_group

        sources_count = self.sources_count

        summarized = self.summarized

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "to_component": to_component,
                "port": port,
                "protocol": protocol,
                "cidr": cidr,
                "security_group": security_group,
                "sources_count": sources_count,
                "summarized": summarized,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        to_component = d.pop("to_component")

        port = d.pop("port")

        protocol = d.pop("protocol")

        cidr = d.pop("cidr")

        security_group = d.pop("security_group")

        sources_count = d.pop("sources_count")

        summarized = d.pop("summarized")

        broad_rule = cls(
            to_component=to_component,
            port=port,
            protocol=protocol,
            cidr=cidr,
            security_group=security_group,
            sources_count=sources_count,
            summarized=summarized,
        )

        broad_rule.additional_properties = d
        return broad_rule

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
