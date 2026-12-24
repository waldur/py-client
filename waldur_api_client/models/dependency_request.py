from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DependencyRequest")


@_attrs_define
class DependencyRequest:
    """
    Attributes:
        from_component (UUID):
        to_component (UUID):
        type_ (Union[Unset, str]): depends_on: the component does not start or work without the other one; these give a
            start order and may not form a cycle. connects_to: traffic only, for information. Default: 'depends_on'.
        criticality (Union[Unset, str]): hard: the component fails when the other one fails. soft: it degrades but keeps
            working. Default: 'hard'.
        port (Union[None, Unset, int]):
        protocol (Union[None, Unset, str]):
        confirmed (Union[Unset, bool]): A detected dependency is a suggestion until confirmed. One a user adds is
            confirmed unless they say otherwise.
        dismissed (Union[Unset, bool]): A detected dependency the user rejected. Kept so that detecting again does not
            suggest it again.
    """

    from_component: UUID
    to_component: UUID
    type_: Union[Unset, str] = "depends_on"
    criticality: Union[Unset, str] = "hard"
    port: Union[None, Unset, int] = UNSET
    protocol: Union[None, Unset, str] = UNSET
    confirmed: Union[Unset, bool] = UNSET
    dismissed: Union[Unset, bool] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_component = str(self.from_component)

        to_component = str(self.to_component)

        type_ = self.type_

        criticality = self.criticality

        port: Union[None, Unset, int]
        if isinstance(self.port, Unset):
            port = UNSET
        else:
            port = self.port

        protocol: Union[None, Unset, str]
        if isinstance(self.protocol, Unset):
            protocol = UNSET
        else:
            protocol = self.protocol

        confirmed = self.confirmed

        dismissed = self.dismissed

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
        if criticality is not UNSET:
            field_dict["criticality"] = criticality
        if port is not UNSET:
            field_dict["port"] = port
        if protocol is not UNSET:
            field_dict["protocol"] = protocol
        if confirmed is not UNSET:
            field_dict["confirmed"] = confirmed
        if dismissed is not UNSET:
            field_dict["dismissed"] = dismissed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        from_component = UUID(d.pop("from_component"))

        to_component = UUID(d.pop("to_component"))

        type_ = d.pop("type", UNSET)

        criticality = d.pop("criticality", UNSET)

        def _parse_port(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        port = _parse_port(d.pop("port", UNSET))

        def _parse_protocol(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        protocol = _parse_protocol(d.pop("protocol", UNSET))

        confirmed = d.pop("confirmed", UNSET)

        dismissed = d.pop("dismissed", UNSET)

        dependency_request = cls(
            from_component=from_component,
            to_component=to_component,
            type_=type_,
            criticality=criticality,
            port=port,
            protocol=protocol,
            confirmed=confirmed,
            dismissed=dismissed,
        )

        dependency_request.additional_properties = d
        return dependency_request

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
