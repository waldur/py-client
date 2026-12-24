from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UserRoleRestoreRequest")


@_attrs_define
class UserRoleRestoreRequest:
    """
    Attributes:
        reason (Union[Unset, str]):
        grant_reason (Union[Unset, str]): Replaces the reason stored on the grant, e.g. the contract it now rests on.
            Left out or blank, the grant keeps its reason.
    """

    reason: Union[Unset, str] = UNSET
    grant_reason: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reason = self.reason

        grant_reason = self.grant_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if reason is not UNSET:
            field_dict["reason"] = reason
        if grant_reason is not UNSET:
            field_dict["grant_reason"] = grant_reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reason = d.pop("reason", UNSET)

        grant_reason = d.pop("grant_reason", UNSET)

        user_role_restore_request = cls(
            reason=reason,
            grant_reason=grant_reason,
        )

        user_role_restore_request.additional_properties = d
        return user_role_restore_request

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
