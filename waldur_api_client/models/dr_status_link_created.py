import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="DRStatusLinkCreated")


@_attrs_define
class DRStatusLinkCreated:
    """
    Attributes:
        url (str):
        uuid (UUID):
        environment (UUID):
        environment_name (str):
        expires_at (datetime.datetime):
        revoked_at (Union[None, datetime.datetime]):
        is_active (bool):
        created_by_name (str):
        created (datetime.datetime):
        token (str): Shown this once: only its hash is kept.
        public_url (str):
        note (Union[Unset, str]): Who the link was given to, for the people managing it.
    """

    url: str
    uuid: UUID
    environment: UUID
    environment_name: str
    expires_at: datetime.datetime
    revoked_at: Union[None, datetime.datetime]
    is_active: bool
    created_by_name: str
    created: datetime.datetime
    token: str
    public_url: str
    note: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        uuid = str(self.uuid)

        environment = str(self.environment)

        environment_name = self.environment_name

        expires_at = self.expires_at.isoformat()

        revoked_at: Union[None, str]
        if isinstance(self.revoked_at, datetime.datetime):
            revoked_at = self.revoked_at.isoformat()
        else:
            revoked_at = self.revoked_at

        is_active = self.is_active

        created_by_name = self.created_by_name

        created = self.created.isoformat()

        token = self.token

        public_url = self.public_url

        note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "url": url,
                "uuid": uuid,
                "environment": environment,
                "environment_name": environment_name,
                "expires_at": expires_at,
                "revoked_at": revoked_at,
                "is_active": is_active,
                "created_by_name": created_by_name,
                "created": created,
                "token": token,
                "public_url": public_url,
            }
        )
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        url = d.pop("url")

        uuid = UUID(d.pop("uuid"))

        environment = UUID(d.pop("environment"))

        environment_name = d.pop("environment_name")

        expires_at = isoparse(d.pop("expires_at"))

        def _parse_revoked_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                revoked_at_type_0 = isoparse(data)

                return revoked_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        revoked_at = _parse_revoked_at(d.pop("revoked_at"))

        is_active = d.pop("is_active")

        created_by_name = d.pop("created_by_name")

        created = isoparse(d.pop("created"))

        token = d.pop("token")

        public_url = d.pop("public_url")

        note = d.pop("note", UNSET)

        dr_status_link_created = cls(
            url=url,
            uuid=uuid,
            environment=environment,
            environment_name=environment_name,
            expires_at=expires_at,
            revoked_at=revoked_at,
            is_active=is_active,
            created_by_name=created_by_name,
            created=created,
            token=token,
            public_url=public_url,
            note=note,
        )

        dr_status_link_created.additional_properties = d
        return dr_status_link_created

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
