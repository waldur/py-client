import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.notification_delivery_status_enum import NotificationDeliveryStatusEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="RoundSentMail")


@_attrs_define
class RoundSentMail:
    """
    Attributes:
        uuid (UUID): The copy's own record.
        sent_at (datetime.datetime): When it was handed to the mail server, or the send was given up.
        proposal_uuid (UUID):
        proposal_name (str):
        proposal_slug (str):
        template (str):
        notification_key (str):
        trigger (str):
        audience (str): The role addressed; never a person.
        step_name (Union[None, str]):
        email (str):
        subject (str):
        status (NotificationDeliveryStatusEnum):
        seen_at (Union[None, datetime.datetime]): When the recipient read it in the portal: opened it, or marked every
            notification as read. Null while unread, and for a copy no portal user is shown.
        step_key (Union[None, Unset, str]):
        user_uuid (Union[None, UUID, Unset]):
        user_full_name (Union[None, Unset, str]):
        email_log_uuid (Union[None, UUID, Unset]): The mail as sent, readable through the proposal's workflow-mails;
            null when it was not sent.
    """

    uuid: UUID
    sent_at: datetime.datetime
    proposal_uuid: UUID
    proposal_name: str
    proposal_slug: str
    template: str
    notification_key: str
    trigger: str
    audience: str
    step_name: Union[None, str]
    email: str
    subject: str
    status: NotificationDeliveryStatusEnum
    seen_at: Union[None, datetime.datetime]
    step_key: Union[None, Unset, str] = UNSET
    user_uuid: Union[None, UUID, Unset] = UNSET
    user_full_name: Union[None, Unset, str] = UNSET
    email_log_uuid: Union[None, UUID, Unset] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = str(self.uuid)

        sent_at = self.sent_at.isoformat()

        proposal_uuid = str(self.proposal_uuid)

        proposal_name = self.proposal_name

        proposal_slug = self.proposal_slug

        template = self.template

        notification_key = self.notification_key

        trigger = self.trigger

        audience = self.audience

        step_name: Union[None, str]
        step_name = self.step_name

        email = self.email

        subject = self.subject

        status = self.status.value

        seen_at: Union[None, str]
        if isinstance(self.seen_at, datetime.datetime):
            seen_at = self.seen_at.isoformat()
        else:
            seen_at = self.seen_at

        step_key: Union[None, Unset, str]
        if isinstance(self.step_key, Unset):
            step_key = UNSET
        else:
            step_key = self.step_key

        user_uuid: Union[None, Unset, str]
        if isinstance(self.user_uuid, Unset):
            user_uuid = UNSET
        elif isinstance(self.user_uuid, UUID):
            user_uuid = str(self.user_uuid)
        else:
            user_uuid = self.user_uuid

        user_full_name: Union[None, Unset, str]
        if isinstance(self.user_full_name, Unset):
            user_full_name = UNSET
        else:
            user_full_name = self.user_full_name

        email_log_uuid: Union[None, Unset, str]
        if isinstance(self.email_log_uuid, Unset):
            email_log_uuid = UNSET
        elif isinstance(self.email_log_uuid, UUID):
            email_log_uuid = str(self.email_log_uuid)
        else:
            email_log_uuid = self.email_log_uuid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "sent_at": sent_at,
                "proposal_uuid": proposal_uuid,
                "proposal_name": proposal_name,
                "proposal_slug": proposal_slug,
                "template": template,
                "notification_key": notification_key,
                "trigger": trigger,
                "audience": audience,
                "step_name": step_name,
                "email": email,
                "subject": subject,
                "status": status,
                "seen_at": seen_at,
            }
        )
        if step_key is not UNSET:
            field_dict["step_key"] = step_key
        if user_uuid is not UNSET:
            field_dict["user_uuid"] = user_uuid
        if user_full_name is not UNSET:
            field_dict["user_full_name"] = user_full_name
        if email_log_uuid is not UNSET:
            field_dict["email_log_uuid"] = email_log_uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        sent_at = isoparse(d.pop("sent_at"))

        proposal_uuid = UUID(d.pop("proposal_uuid"))

        proposal_name = d.pop("proposal_name")

        proposal_slug = d.pop("proposal_slug")

        template = d.pop("template")

        notification_key = d.pop("notification_key")

        trigger = d.pop("trigger")

        audience = d.pop("audience")

        def _parse_step_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        step_name = _parse_step_name(d.pop("step_name"))

        email = d.pop("email")

        subject = d.pop("subject")

        status = NotificationDeliveryStatusEnum(d.pop("status"))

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

        def _parse_step_key(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        step_key = _parse_step_key(d.pop("step_key", UNSET))

        def _parse_user_uuid(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                user_uuid_type_0 = UUID(data)

                return user_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        user_uuid = _parse_user_uuid(d.pop("user_uuid", UNSET))

        def _parse_user_full_name(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        user_full_name = _parse_user_full_name(d.pop("user_full_name", UNSET))

        def _parse_email_log_uuid(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                email_log_uuid_type_0 = UUID(data)

                return email_log_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        email_log_uuid = _parse_email_log_uuid(d.pop("email_log_uuid", UNSET))

        round_sent_mail = cls(
            uuid=uuid,
            sent_at=sent_at,
            proposal_uuid=proposal_uuid,
            proposal_name=proposal_name,
            proposal_slug=proposal_slug,
            template=template,
            notification_key=notification_key,
            trigger=trigger,
            audience=audience,
            step_name=step_name,
            email=email,
            subject=subject,
            status=status,
            seen_at=seen_at,
            step_key=step_key,
            user_uuid=user_uuid,
            user_full_name=user_full_name,
            email_log_uuid=email_log_uuid,
        )

        round_sent_mail.additional_properties = d
        return round_sent_mail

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
