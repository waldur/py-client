import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="Dependency")


@_attrs_define
class Dependency:
    """
    Attributes:
        url (str):
        uuid (UUID):
        environment (UUID):
        from_component (UUID):
        from_component_name (str):
        to_component (UUID):
        to_component_name (str):
        origin (str): detected (from security-group rules) or user.
        detail (Any):
        unbacked_since (Union[None, datetime.datetime]): When the security-group rules stopped admitting this
            dependency, though they once did; null while they admit it, or for one no rule ever backed.
        created (datetime.datetime):
        modified (datetime.datetime):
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

    url: str
    uuid: UUID
    environment: UUID
    from_component: UUID
    from_component_name: str
    to_component: UUID
    to_component_name: str
    origin: str
    detail: Any
    unbacked_since: Union[None, datetime.datetime]
    created: datetime.datetime
    modified: datetime.datetime
    type_: Union[Unset, str] = "depends_on"
    criticality: Union[Unset, str] = "hard"
    port: Union[None, Unset, int] = UNSET
    protocol: Union[None, Unset, str] = UNSET
    confirmed: Union[Unset, bool] = UNSET
    dismissed: Union[Unset, bool] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        uuid = str(self.uuid)

        environment = str(self.environment)

        from_component = str(self.from_component)

        from_component_name = self.from_component_name

        to_component = str(self.to_component)

        to_component_name = self.to_component_name

        origin = self.origin

        detail = self.detail

        unbacked_since: Union[None, str]
        if isinstance(self.unbacked_since, datetime.datetime):
            unbacked_since = self.unbacked_since.isoformat()
        else:
            unbacked_since = self.unbacked_since

        created = self.created.isoformat()

        modified = self.modified.isoformat()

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
                "url": url,
                "uuid": uuid,
                "environment": environment,
                "from_component": from_component,
                "from_component_name": from_component_name,
                "to_component": to_component,
                "to_component_name": to_component_name,
                "origin": origin,
                "detail": detail,
                "unbacked_since": unbacked_since,
                "created": created,
                "modified": modified,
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
        url = d.pop("url")

        uuid = UUID(d.pop("uuid"))

        environment = UUID(d.pop("environment"))

        from_component = UUID(d.pop("from_component"))

        from_component_name = d.pop("from_component_name")

        to_component = UUID(d.pop("to_component"))

        to_component_name = d.pop("to_component_name")

        origin = d.pop("origin")

        detail = d.pop("detail")

        def _parse_unbacked_since(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                unbacked_since_type_0 = isoparse(data)

                return unbacked_since_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        unbacked_since = _parse_unbacked_since(d.pop("unbacked_since"))

        created = isoparse(d.pop("created"))

        modified = isoparse(d.pop("modified"))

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

        dependency = cls(
            url=url,
            uuid=uuid,
            environment=environment,
            from_component=from_component,
            from_component_name=from_component_name,
            to_component=to_component,
            to_component_name=to_component_name,
            origin=origin,
            detail=detail,
            unbacked_since=unbacked_since,
            created=created,
            modified=modified,
            type_=type_,
            criticality=criticality,
            port=port,
            protocol=protocol,
            confirmed=confirmed,
            dismissed=dismissed,
        )

        dependency.additional_properties = d
        return dependency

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
