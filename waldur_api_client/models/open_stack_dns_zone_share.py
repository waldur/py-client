import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="OpenStackDnsZoneShare")


@_attrs_define
class OpenStackDnsZoneShare:
    """
    Attributes:
        uuid (Union[Unset, UUID]):
        target_project_id (Union[Unset, str]): OpenStack project the zone is shared with
        target_tenant (Union[None, Unset, str]):
        target_tenant_uuid (Union[None, UUID, Unset]):
        target_tenant_name (Union[None, Unset, str]):
        created (Union[Unset, datetime.datetime]):
    """

    uuid: Union[Unset, UUID] = UNSET
    target_project_id: Union[Unset, str] = UNSET
    target_tenant: Union[None, Unset, str] = UNSET
    target_tenant_uuid: Union[None, UUID, Unset] = UNSET
    target_tenant_name: Union[None, Unset, str] = UNSET
    created: Union[Unset, datetime.datetime] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid: Union[Unset, str] = UNSET
        if not isinstance(self.uuid, Unset):
            uuid = str(self.uuid)

        target_project_id = self.target_project_id

        target_tenant: Union[None, Unset, str]
        if isinstance(self.target_tenant, Unset):
            target_tenant = UNSET
        else:
            target_tenant = self.target_tenant

        target_tenant_uuid: Union[None, Unset, str]
        if isinstance(self.target_tenant_uuid, Unset):
            target_tenant_uuid = UNSET
        elif isinstance(self.target_tenant_uuid, UUID):
            target_tenant_uuid = str(self.target_tenant_uuid)
        else:
            target_tenant_uuid = self.target_tenant_uuid

        target_tenant_name: Union[None, Unset, str]
        if isinstance(self.target_tenant_name, Unset):
            target_tenant_name = UNSET
        else:
            target_tenant_name = self.target_tenant_name

        created: Union[Unset, str] = UNSET
        if not isinstance(self.created, Unset):
            created = self.created.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if target_project_id is not UNSET:
            field_dict["target_project_id"] = target_project_id
        if target_tenant is not UNSET:
            field_dict["target_tenant"] = target_tenant
        if target_tenant_uuid is not UNSET:
            field_dict["target_tenant_uuid"] = target_tenant_uuid
        if target_tenant_name is not UNSET:
            field_dict["target_tenant_name"] = target_tenant_name
        if created is not UNSET:
            field_dict["created"] = created

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _uuid = d.pop("uuid", UNSET)
        uuid: Union[Unset, UUID]
        if isinstance(_uuid, Unset):
            uuid = UNSET
        else:
            uuid = UUID(_uuid)

        target_project_id = d.pop("target_project_id", UNSET)

        def _parse_target_tenant(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        target_tenant = _parse_target_tenant(d.pop("target_tenant", UNSET))

        def _parse_target_tenant_uuid(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                target_tenant_uuid_type_0 = UUID(data)

                return target_tenant_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        target_tenant_uuid = _parse_target_tenant_uuid(d.pop("target_tenant_uuid", UNSET))

        def _parse_target_tenant_name(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        target_tenant_name = _parse_target_tenant_name(d.pop("target_tenant_name", UNSET))

        _created = d.pop("created", UNSET)
        created: Union[Unset, datetime.datetime]
        if isinstance(_created, Unset):
            created = UNSET
        else:
            created = isoparse(_created)

        open_stack_dns_zone_share = cls(
            uuid=uuid,
            target_project_id=target_project_id,
            target_tenant=target_tenant,
            target_tenant_uuid=target_tenant_uuid,
            target_tenant_name=target_tenant_name,
            created=created,
        )

        open_stack_dns_zone_share.additional_properties = d
        return open_stack_dns_zone_share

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
