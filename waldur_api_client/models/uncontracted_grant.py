from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="UncontractedGrant")


@_attrs_define
class UncontractedGrant:
    """
    Attributes:
        user_uuid (UUID):
        user_full_name (str):
        user_email (str):
        role_name (str):
        round_uuid (Union[None, UUID]):
        round_name (Union[None, str]):
    """

    user_uuid: UUID
    user_full_name: str
    user_email: str
    role_name: str
    round_uuid: Union[None, UUID]
    round_name: Union[None, str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        user_uuid = str(self.user_uuid)

        user_full_name = self.user_full_name

        user_email = self.user_email

        role_name = self.role_name

        round_uuid: Union[None, str]
        if isinstance(self.round_uuid, UUID):
            round_uuid = str(self.round_uuid)
        else:
            round_uuid = self.round_uuid

        round_name: Union[None, str]
        round_name = self.round_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "user_uuid": user_uuid,
                "user_full_name": user_full_name,
                "user_email": user_email,
                "role_name": role_name,
                "round_uuid": round_uuid,
                "round_name": round_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        user_uuid = UUID(d.pop("user_uuid"))

        user_full_name = d.pop("user_full_name")

        user_email = d.pop("user_email")

        role_name = d.pop("role_name")

        def _parse_round_uuid(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                round_uuid_type_0 = UUID(data)

                return round_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        round_uuid = _parse_round_uuid(d.pop("round_uuid"))

        def _parse_round_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        round_name = _parse_round_name(d.pop("round_name"))

        uncontracted_grant = cls(
            user_uuid=user_uuid,
            user_full_name=user_full_name,
            user_email=user_email,
            role_name=role_name,
            round_uuid=round_uuid,
            round_name=round_name,
        )

        uncontracted_grant.additional_properties = d
        return uncontracted_grant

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
