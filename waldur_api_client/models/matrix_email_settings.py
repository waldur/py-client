import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.email_level_enum import EmailLevelEnum

T = TypeVar("T", bound="MatrixEmailSettings")


@_attrs_define
class MatrixEmailSettings:
    """
    Attributes:
        email_level (EmailLevelEnum):
        pause_until (Union[None, datetime.datetime]): No chat mail is sent before this time; at most 7 days ahead. A
            past time ends the pause.
        mail_available (bool): Whether the operator has switched chat mail on; if not, no level sends anything.
    """

    email_level: EmailLevelEnum
    pause_until: Union[None, datetime.datetime]
    mail_available: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email_level = self.email_level.value

        pause_until: Union[None, str]
        if isinstance(self.pause_until, datetime.datetime):
            pause_until = self.pause_until.isoformat()
        else:
            pause_until = self.pause_until

        mail_available = self.mail_available

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "email_level": email_level,
                "pause_until": pause_until,
                "mail_available": mail_available,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email_level = EmailLevelEnum(d.pop("email_level"))

        def _parse_pause_until(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pause_until_type_0 = isoparse(data)

                return pause_until_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        pause_until = _parse_pause_until(d.pop("pause_until"))

        mail_available = d.pop("mail_available")

        matrix_email_settings = cls(
            email_level=email_level,
            pause_until=pause_until,
            mail_available=mail_available,
        )

        matrix_email_settings.additional_properties = d
        return matrix_email_settings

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
