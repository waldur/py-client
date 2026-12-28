from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProjectTeamMember")


@_attrs_define
class ProjectTeamMember:
    """
    Attributes:
        user_uuid (Union[Unset, UUID]):
        user_full_name (Union[Unset, str]):
        user_username (Union[Unset, str]):
        user_email (Union[Unset, str]):
        role_name (Union[Unset, str]):
        role_uuid (Union[Unset, UUID]):
    """

    user_uuid: Union[Unset, UUID] = UNSET
    user_full_name: Union[Unset, str] = UNSET
    user_username: Union[Unset, str] = UNSET
    user_email: Union[Unset, str] = UNSET
    role_name: Union[Unset, str] = UNSET
    role_uuid: Union[Unset, UUID] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        user_uuid: Union[Unset, str] = UNSET
        if not isinstance(self.user_uuid, Unset):
            user_uuid = str(self.user_uuid)

        user_full_name = self.user_full_name

        user_username = self.user_username

        user_email = self.user_email

        role_name = self.role_name

        role_uuid: Union[Unset, str] = UNSET
        if not isinstance(self.role_uuid, Unset):
            role_uuid = str(self.role_uuid)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if user_uuid is not UNSET:
            field_dict["user_uuid"] = user_uuid
        if user_full_name is not UNSET:
            field_dict["user_full_name"] = user_full_name
        if user_username is not UNSET:
            field_dict["user_username"] = user_username
        if user_email is not UNSET:
            field_dict["user_email"] = user_email
        if role_name is not UNSET:
            field_dict["role_name"] = role_name
        if role_uuid is not UNSET:
            field_dict["role_uuid"] = role_uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _user_uuid = d.pop("user_uuid", UNSET)
        user_uuid: Union[Unset, UUID]
        if isinstance(_user_uuid, Unset):
            user_uuid = UNSET
        else:
            user_uuid = UUID(_user_uuid)

        user_full_name = d.pop("user_full_name", UNSET)

        user_username = d.pop("user_username", UNSET)

        user_email = d.pop("user_email", UNSET)

        role_name = d.pop("role_name", UNSET)

        _role_uuid = d.pop("role_uuid", UNSET)
        role_uuid: Union[Unset, UUID]
        if isinstance(_role_uuid, Unset):
            role_uuid = UNSET
        else:
            role_uuid = UUID(_role_uuid)

        project_team_member = cls(
            user_uuid=user_uuid,
            user_full_name=user_full_name,
            user_username=user_username,
            user_email=user_email,
            role_name=role_name,
            role_uuid=role_uuid,
        )

        project_team_member.additional_properties = d
        return project_team_member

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
