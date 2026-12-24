from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RoundTeamCopySkipped")


@_attrs_define
class RoundTeamCopySkipped:
    """
    Attributes:
        user_uuid (UUID):
        user_full_name (str):
        role_name (str):
        reason (str): Why the role was not copied.
    """

    user_uuid: UUID
    user_full_name: str
    role_name: str
    reason: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        user_uuid = str(self.user_uuid)

        user_full_name = self.user_full_name

        role_name = self.role_name

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "user_uuid": user_uuid,
                "user_full_name": user_full_name,
                "role_name": role_name,
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        user_uuid = UUID(d.pop("user_uuid"))

        user_full_name = d.pop("user_full_name")

        role_name = d.pop("role_name")

        reason = d.pop("reason")

        round_team_copy_skipped = cls(
            user_uuid=user_uuid,
            user_full_name=user_full_name,
            role_name=role_name,
            reason=reason,
        )

        round_team_copy_skipped.additional_properties = d
        return round_team_copy_skipped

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
