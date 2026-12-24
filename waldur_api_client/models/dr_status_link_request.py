import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="DRStatusLinkRequest")


@_attrs_define
class DRStatusLinkRequest:
    """
    Attributes:
        environment (UUID):
        expires_at (datetime.datetime):
        note (Union[Unset, str]): Who the link was given to, for the people managing it.
    """

    environment: UUID
    expires_at: datetime.datetime
    note: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        environment = str(self.environment)

        expires_at = self.expires_at.isoformat()

        note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "environment": environment,
                "expires_at": expires_at,
            }
        )
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        environment = UUID(d.pop("environment"))

        expires_at = isoparse(d.pop("expires_at"))

        note = d.pop("note", UNSET)

        dr_status_link_request = cls(
            environment=environment,
            expires_at=expires_at,
            note=note,
        )

        dr_status_link_request.additional_properties = d
        return dr_status_link_request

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
