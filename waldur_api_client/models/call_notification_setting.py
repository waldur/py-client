import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.mail_type_enum import MailTypeEnum

T = TypeVar("T", bound="CallNotificationSetting")


@_attrs_define
class CallNotificationSetting:
    """
    Attributes:
        mail_type (MailTypeEnum):
        label (str):
        audience (str):
        is_enabled (bool): Whether the call leaves the mail switched on.
        enabled_by_portal (bool): Whether the mail is switched on for the whole portal. One switched off there is not
            sent, whatever the call says.
        updated_by_name (Union[None, str]):
        modified (Union[None, datetime.datetime]):
    """

    mail_type: MailTypeEnum
    label: str
    audience: str
    is_enabled: bool
    enabled_by_portal: bool
    updated_by_name: Union[None, str]
    modified: Union[None, datetime.datetime]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mail_type = self.mail_type.value

        label = self.label

        audience = self.audience

        is_enabled = self.is_enabled

        enabled_by_portal = self.enabled_by_portal

        updated_by_name: Union[None, str]
        updated_by_name = self.updated_by_name

        modified: Union[None, str]
        if isinstance(self.modified, datetime.datetime):
            modified = self.modified.isoformat()
        else:
            modified = self.modified

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "mail_type": mail_type,
                "label": label,
                "audience": audience,
                "is_enabled": is_enabled,
                "enabled_by_portal": enabled_by_portal,
                "updated_by_name": updated_by_name,
                "modified": modified,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        mail_type = MailTypeEnum(d.pop("mail_type"))

        label = d.pop("label")

        audience = d.pop("audience")

        is_enabled = d.pop("is_enabled")

        enabled_by_portal = d.pop("enabled_by_portal")

        def _parse_updated_by_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        updated_by_name = _parse_updated_by_name(d.pop("updated_by_name"))

        def _parse_modified(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                modified_type_0 = isoparse(data)

                return modified_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        modified = _parse_modified(d.pop("modified"))

        call_notification_setting = cls(
            mail_type=mail_type,
            label=label,
            audience=audience,
            is_enabled=is_enabled,
            enabled_by_portal=enabled_by_portal,
            updated_by_name=updated_by_name,
            modified=modified,
        )

        call_notification_setting.additional_properties = d
        return call_notification_setting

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
