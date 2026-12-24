import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.notification_delivery_status_enum import NotificationDeliveryStatusEnum
from ..models.notification_source_enum import NotificationSourceEnum

T = TypeVar("T", bound="MyNotification")


@_attrs_define
class MyNotification:
    """
    Attributes:
        uuid (UUID):
        url (str):
        created (datetime.datetime):
        notification_key (str):
        status (NotificationDeliveryStatusEnum):
        email (str):
        subject (str):
        body_text (str):
        body_html (str):
        seen_at (Union[None, datetime.datetime]):
        redacted (bool): Whether a secret the notification carried (a password, a token, a link with one) was removed
            from the subject or a body stored here: the mail itself has it.
        source (NotificationSourceEnum):
        matched_by_address (bool): Shown because it was sent to the user's address, not recorded for the user: read-
            only, and its email is the user's own address, whoever else received it.
        scope_type (Union[None, str]): The type of the object the notification is about, as ``app_label.model``; null
            unless the caller may see the object.
        scope_uuid (Union[None, UUID]): The uuid of the object the notification is about; null unless the caller may see
            the object.
    """

    uuid: UUID
    url: str
    created: datetime.datetime
    notification_key: str
    status: NotificationDeliveryStatusEnum
    email: str
    subject: str
    body_text: str
    body_html: str
    seen_at: Union[None, datetime.datetime]
    redacted: bool
    source: NotificationSourceEnum
    matched_by_address: bool
    scope_type: Union[None, str]
    scope_uuid: Union[None, UUID]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = str(self.uuid)

        url = self.url

        created = self.created.isoformat()

        notification_key = self.notification_key

        status = self.status.value

        email = self.email

        subject = self.subject

        body_text = self.body_text

        body_html = self.body_html

        seen_at: Union[None, str]
        if isinstance(self.seen_at, datetime.datetime):
            seen_at = self.seen_at.isoformat()
        else:
            seen_at = self.seen_at

        redacted = self.redacted

        source = self.source.value

        matched_by_address = self.matched_by_address

        scope_type: Union[None, str]
        scope_type = self.scope_type

        scope_uuid: Union[None, str]
        if isinstance(self.scope_uuid, UUID):
            scope_uuid = str(self.scope_uuid)
        else:
            scope_uuid = self.scope_uuid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "url": url,
                "created": created,
                "notification_key": notification_key,
                "status": status,
                "email": email,
                "subject": subject,
                "body_text": body_text,
                "body_html": body_html,
                "seen_at": seen_at,
                "redacted": redacted,
                "source": source,
                "matched_by_address": matched_by_address,
                "scope_type": scope_type,
                "scope_uuid": scope_uuid,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        url = d.pop("url")

        created = isoparse(d.pop("created"))

        notification_key = d.pop("notification_key")

        status = NotificationDeliveryStatusEnum(d.pop("status"))

        email = d.pop("email")

        subject = d.pop("subject")

        body_text = d.pop("body_text")

        body_html = d.pop("body_html")

        def _parse_seen_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                seen_at_type_0 = isoparse(data)

                return seen_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        seen_at = _parse_seen_at(d.pop("seen_at"))

        redacted = d.pop("redacted")

        source = NotificationSourceEnum(d.pop("source"))

        matched_by_address = d.pop("matched_by_address")

        def _parse_scope_type(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        scope_type = _parse_scope_type(d.pop("scope_type"))

        def _parse_scope_uuid(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                scope_uuid_type_0 = UUID(data)

                return scope_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        scope_uuid = _parse_scope_uuid(d.pop("scope_uuid"))

        my_notification = cls(
            uuid=uuid,
            url=url,
            created=created,
            notification_key=notification_key,
            status=status,
            email=email,
            subject=subject,
            body_text=body_text,
            body_html=body_html,
            seen_at=seen_at,
            redacted=redacted,
            source=source,
            matched_by_address=matched_by_address,
            scope_type=scope_type,
            scope_uuid=scope_uuid,
        )

        my_notification.additional_properties = d
        return my_notification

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
