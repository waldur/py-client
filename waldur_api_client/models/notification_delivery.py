import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.notification_delivery_status_enum import NotificationDeliveryStatusEnum

T = TypeVar("T", bound="NotificationDelivery")


@_attrs_define
class NotificationDelivery:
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
        user_uuid (Union[None, UUID]):
        user_username (Union[None, str]):
        email_log_uuid (Union[None, UUID]):
        message_id (str):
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
    user_uuid: Union[None, UUID]
    user_username: Union[None, str]
    email_log_uuid: Union[None, UUID]
    message_id: str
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

        user_uuid: Union[None, str]
        if isinstance(self.user_uuid, UUID):
            user_uuid = str(self.user_uuid)
        else:
            user_uuid = self.user_uuid

        user_username: Union[None, str]
        user_username = self.user_username

        email_log_uuid: Union[None, str]
        if isinstance(self.email_log_uuid, UUID):
            email_log_uuid = str(self.email_log_uuid)
        else:
            email_log_uuid = self.email_log_uuid

        message_id = self.message_id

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
                "user_uuid": user_uuid,
                "user_username": user_username,
                "email_log_uuid": email_log_uuid,
                "message_id": message_id,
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

        def _parse_user_uuid(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                user_uuid_type_0 = UUID(data)

                return user_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        user_uuid = _parse_user_uuid(d.pop("user_uuid"))

        def _parse_user_username(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        user_username = _parse_user_username(d.pop("user_username"))

        def _parse_email_log_uuid(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                email_log_uuid_type_0 = UUID(data)

                return email_log_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        email_log_uuid = _parse_email_log_uuid(d.pop("email_log_uuid"))

        message_id = d.pop("message_id")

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

        notification_delivery = cls(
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
            user_uuid=user_uuid,
            user_username=user_username,
            email_log_uuid=email_log_uuid,
            message_id=message_id,
            scope_type=scope_type,
            scope_uuid=scope_uuid,
        )

        notification_delivery.additional_properties = d
        return notification_delivery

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
