from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.member_sync_status_entry_scope_type_enum import MemberSyncStatusEntryScopeTypeEnum

T = TypeVar("T", bound="UserResourceRole")


@_attrs_define
class UserResourceRole:
    """
    Attributes:
        scope_type (MemberSyncStatusEntryScopeTypeEnum):
        role_name (str):
        resource_uuid (str):
        resource_backend_id (str):
        resource_project_uuid (Union[None, str]):
        resource_project_backend_id (Union[None, str]):
    """

    scope_type: MemberSyncStatusEntryScopeTypeEnum
    role_name: str
    resource_uuid: str
    resource_backend_id: str
    resource_project_uuid: Union[None, str]
    resource_project_backend_id: Union[None, str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        scope_type = self.scope_type.value

        role_name = self.role_name

        resource_uuid = self.resource_uuid

        resource_backend_id = self.resource_backend_id

        resource_project_uuid: Union[None, str]
        resource_project_uuid = self.resource_project_uuid

        resource_project_backend_id: Union[None, str]
        resource_project_backend_id = self.resource_project_backend_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "scope_type": scope_type,
                "role_name": role_name,
                "resource_uuid": resource_uuid,
                "resource_backend_id": resource_backend_id,
                "resource_project_uuid": resource_project_uuid,
                "resource_project_backend_id": resource_project_backend_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        scope_type = MemberSyncStatusEntryScopeTypeEnum(d.pop("scope_type"))

        role_name = d.pop("role_name")

        resource_uuid = d.pop("resource_uuid")

        resource_backend_id = d.pop("resource_backend_id")

        def _parse_resource_project_uuid(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        resource_project_uuid = _parse_resource_project_uuid(d.pop("resource_project_uuid"))

        def _parse_resource_project_backend_id(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        resource_project_backend_id = _parse_resource_project_backend_id(d.pop("resource_project_backend_id"))

        user_resource_role = cls(
            scope_type=scope_type,
            role_name=role_name,
            resource_uuid=resource_uuid,
            resource_backend_id=resource_backend_id,
            resource_project_uuid=resource_project_uuid,
            resource_project_backend_id=resource_project_backend_id,
        )

        user_resource_role.additional_properties = d
        return user_resource_role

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
