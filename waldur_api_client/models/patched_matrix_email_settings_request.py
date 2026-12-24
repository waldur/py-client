import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.email_level_enum import EmailLevelEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="PatchedMatrixEmailSettingsRequest")


@_attrs_define
class PatchedMatrixEmailSettingsRequest:
    """
    Attributes:
        email_level (Union[Unset, EmailLevelEnum]):
        pause_until (Union[None, Unset, datetime.datetime]): No chat mail is sent before this time; at most 7 days
            ahead. A past time ends the pause.
    """

    email_level: Union[Unset, EmailLevelEnum] = UNSET
    pause_until: Union[None, Unset, datetime.datetime] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email_level: Union[Unset, str] = UNSET
        if not isinstance(self.email_level, Unset):
            email_level = self.email_level.value

        pause_until: Union[None, Unset, str]
        if isinstance(self.pause_until, Unset):
            pause_until = UNSET
        elif isinstance(self.pause_until, datetime.datetime):
            pause_until = self.pause_until.isoformat()
        else:
            pause_until = self.pause_until

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if email_level is not UNSET:
            field_dict["email_level"] = email_level
        if pause_until is not UNSET:
            field_dict["pause_until"] = pause_until

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _email_level = d.pop("email_level", UNSET)
        email_level: Union[Unset, EmailLevelEnum]
        if isinstance(_email_level, Unset):
            email_level = UNSET
        else:
            email_level = EmailLevelEnum(_email_level)

        def _parse_pause_until(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pause_until_type_0 = isoparse(data)

                return pause_until_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        pause_until = _parse_pause_until(d.pop("pause_until", UNSET))

        patched_matrix_email_settings_request = cls(
            email_level=email_level,
            pause_until=pause_until,
        )

        patched_matrix_email_settings_request.additional_properties = d
        return patched_matrix_email_settings_request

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
