import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="DedicatedUserTokenCreateRequest")


@_attrs_define
class DedicatedUserTokenCreateRequest:
    """
    Attributes:
        template (str):
        target_type (str):
        name (str):
        expires_at (datetime.datetime):
        target_uuid (Union[Unset, UUID]): A single target; or give target_uuids.
        target_uuids (Union[Unset, list[UUID]]): Several targets of target_type, such as the offerings one site agent
            serves: the user gets the role on each, and the token is bound to all of them.
        username (Union[Unset, str]): Of the new user; derived from the target when left out.
        features (Union[Unset, list[str]]): Keys of the template's optional features to add.
        allowed_networks (Union[Unset, list[str]]):
    """

    template: str
    target_type: str
    name: str
    expires_at: datetime.datetime
    target_uuid: Union[Unset, UUID] = UNSET
    target_uuids: Union[Unset, list[UUID]] = UNSET
    username: Union[Unset, str] = UNSET
    features: Union[Unset, list[str]] = UNSET
    allowed_networks: Union[Unset, list[str]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        template = self.template

        target_type = self.target_type

        name = self.name

        expires_at = self.expires_at.isoformat()

        target_uuid: Union[Unset, str] = UNSET
        if not isinstance(self.target_uuid, Unset):
            target_uuid = str(self.target_uuid)

        target_uuids: Union[Unset, list[str]] = UNSET
        if not isinstance(self.target_uuids, Unset):
            target_uuids = []
            for target_uuids_item_data in self.target_uuids:
                target_uuids_item = str(target_uuids_item_data)
                target_uuids.append(target_uuids_item)

        username = self.username

        features: Union[Unset, list[str]] = UNSET
        if not isinstance(self.features, Unset):
            features = self.features

        allowed_networks: Union[Unset, list[str]] = UNSET
        if not isinstance(self.allowed_networks, Unset):
            allowed_networks = self.allowed_networks

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "template": template,
                "target_type": target_type,
                "name": name,
                "expires_at": expires_at,
            }
        )
        if target_uuid is not UNSET:
            field_dict["target_uuid"] = target_uuid
        if target_uuids is not UNSET:
            field_dict["target_uuids"] = target_uuids
        if username is not UNSET:
            field_dict["username"] = username
        if features is not UNSET:
            field_dict["features"] = features
        if allowed_networks is not UNSET:
            field_dict["allowed_networks"] = allowed_networks

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        template = d.pop("template")

        target_type = d.pop("target_type")

        name = d.pop("name")

        expires_at = isoparse(d.pop("expires_at"))

        _target_uuid = d.pop("target_uuid", UNSET)
        target_uuid: Union[Unset, UUID]
        if isinstance(_target_uuid, Unset):
            target_uuid = UNSET
        else:
            target_uuid = UUID(_target_uuid)

        target_uuids = []
        _target_uuids = d.pop("target_uuids", UNSET)
        for target_uuids_item_data in _target_uuids or []:
            target_uuids_item = UUID(target_uuids_item_data)

            target_uuids.append(target_uuids_item)

        username = d.pop("username", UNSET)

        features = cast(list[str], d.pop("features", UNSET))

        allowed_networks = cast(list[str], d.pop("allowed_networks", UNSET))

        dedicated_user_token_create_request = cls(
            template=template,
            target_type=target_type,
            name=name,
            expires_at=expires_at,
            target_uuid=target_uuid,
            target_uuids=target_uuids,
            username=username,
            features=features,
            allowed_networks=allowed_networks,
        )

        dedicated_user_token_create_request.additional_properties = d
        return dedicated_user_token_create_request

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
