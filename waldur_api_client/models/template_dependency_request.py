from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.template_dependency_type_enum import TemplateDependencyTypeEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="TemplateDependencyRequest")


@_attrs_define
class TemplateDependencyRequest:
    """
    Attributes:
        from_component (str): Component name.
        to_component (str): Component name.
        type_ (Union[Unset, TemplateDependencyTypeEnum]):  Default: TemplateDependencyTypeEnum.DEPENDS_ON.
        port (Union[None, Unset, int]):
        protocol (Union[Unset, str]):
    """

    from_component: str
    to_component: str
    type_: Union[Unset, TemplateDependencyTypeEnum] = TemplateDependencyTypeEnum.DEPENDS_ON
    port: Union[None, Unset, int] = UNSET
    protocol: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_component = self.from_component

        to_component = self.to_component

        type_: Union[Unset, str] = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        port: Union[None, Unset, int]
        if isinstance(self.port, Unset):
            port = UNSET
        else:
            port = self.port

        protocol = self.protocol

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "from_component": from_component,
                "to_component": to_component,
            }
        )
        if type_ is not UNSET:
            field_dict["type"] = type_
        if port is not UNSET:
            field_dict["port"] = port
        if protocol is not UNSET:
            field_dict["protocol"] = protocol

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        from_component = d.pop("from_component")

        to_component = d.pop("to_component")

        _type_ = d.pop("type", UNSET)
        type_: Union[Unset, TemplateDependencyTypeEnum]
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = TemplateDependencyTypeEnum(_type_)

        def _parse_port(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        port = _parse_port(d.pop("port", UNSET))

        protocol = d.pop("protocol", UNSET)

        template_dependency_request = cls(
            from_component=from_component,
            to_component=to_component,
            type_=type_,
            port=port,
            protocol=protocol,
        )

        template_dependency_request.additional_properties = d
        return template_dependency_request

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
