import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.origin_enum import OriginEnum

T = TypeVar("T", bound="Binding")


@_attrs_define
class Binding:
    """
    Attributes:
        url (str):
        uuid (UUID):
        component (UUID):
        component_name (str):
        environment (UUID):
        resource_uuid (str):
        resource_name (str):
        scope_kind (str):
        scope_name (str):
        origin (OriginEnum):
        bound_at (datetime.datetime):
        unbound_at (Union[None, datetime.datetime]):
        unbind_reason (str):
        is_live (bool):
    """

    url: str
    uuid: UUID
    component: UUID
    component_name: str
    environment: UUID
    resource_uuid: str
    resource_name: str
    scope_kind: str
    scope_name: str
    origin: OriginEnum
    bound_at: datetime.datetime
    unbound_at: Union[None, datetime.datetime]
    unbind_reason: str
    is_live: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        uuid = str(self.uuid)

        component = str(self.component)

        component_name = self.component_name

        environment = str(self.environment)

        resource_uuid = self.resource_uuid

        resource_name = self.resource_name

        scope_kind = self.scope_kind

        scope_name = self.scope_name

        origin = self.origin.value

        bound_at = self.bound_at.isoformat()

        unbound_at: Union[None, str]
        if isinstance(self.unbound_at, datetime.datetime):
            unbound_at = self.unbound_at.isoformat()
        else:
            unbound_at = self.unbound_at

        unbind_reason = self.unbind_reason

        is_live = self.is_live

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "url": url,
                "uuid": uuid,
                "component": component,
                "component_name": component_name,
                "environment": environment,
                "resource_uuid": resource_uuid,
                "resource_name": resource_name,
                "scope_kind": scope_kind,
                "scope_name": scope_name,
                "origin": origin,
                "bound_at": bound_at,
                "unbound_at": unbound_at,
                "unbind_reason": unbind_reason,
                "is_live": is_live,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        url = d.pop("url")

        uuid = UUID(d.pop("uuid"))

        component = UUID(d.pop("component"))

        component_name = d.pop("component_name")

        environment = UUID(d.pop("environment"))

        resource_uuid = d.pop("resource_uuid")

        resource_name = d.pop("resource_name")

        scope_kind = d.pop("scope_kind")

        scope_name = d.pop("scope_name")

        origin = OriginEnum(d.pop("origin"))

        bound_at = isoparse(d.pop("bound_at"))

        def _parse_unbound_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                unbound_at_type_0 = isoparse(data)

                return unbound_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        unbound_at = _parse_unbound_at(d.pop("unbound_at"))

        unbind_reason = d.pop("unbind_reason")

        is_live = d.pop("is_live")

        binding = cls(
            url=url,
            uuid=uuid,
            component=component,
            component_name=component_name,
            environment=environment,
            resource_uuid=resource_uuid,
            resource_name=resource_name,
            scope_kind=scope_kind,
            scope_name=scope_name,
            origin=origin,
            bound_at=bound_at,
            unbound_at=unbound_at,
            unbind_reason=unbind_reason,
            is_live=is_live,
        )

        binding.additional_properties = d
        return binding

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
