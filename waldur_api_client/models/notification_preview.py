import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.notification_preview_deadline_source_enum import NotificationPreviewDeadlineSourceEnum
from ..models.notification_preview_source_enum import NotificationPreviewSourceEnum

T = TypeVar("T", bound="NotificationPreview")


@_attrs_define
class NotificationPreview:
    """
    Attributes:
        key (str):
        mail_type (str):
        variant (str):
        label (str):
        audience (str):
        notification (str):
        enabled (bool): Whether the portal sends this notification at all.
        source (NotificationPreviewSourceEnum):
        step (Union[None, str]):
        trigger (Union[None, str]):
        recipient (Union[None, str]):
        deadline (Union[None, datetime.datetime]): The step's deadline the mail names: its due date in the round's
            schedule, on the call's working calendar.
        deadline_source (Union[None, NotificationPreviewDeadlineSourceEnum]):
        subject (str):
        text (str):
        html (str):
    """

    key: str
    mail_type: str
    variant: str
    label: str
    audience: str
    notification: str
    enabled: bool
    source: NotificationPreviewSourceEnum
    step: Union[None, str]
    trigger: Union[None, str]
    recipient: Union[None, str]
    deadline: Union[None, datetime.datetime]
    deadline_source: Union[None, NotificationPreviewDeadlineSourceEnum]
    subject: str
    text: str
    html: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        mail_type = self.mail_type

        variant = self.variant

        label = self.label

        audience = self.audience

        notification = self.notification

        enabled = self.enabled

        source = self.source.value

        step: Union[None, str]
        step = self.step

        trigger: Union[None, str]
        trigger = self.trigger

        recipient: Union[None, str]
        recipient = self.recipient

        deadline: Union[None, str]
        if isinstance(self.deadline, datetime.datetime):
            deadline = self.deadline.isoformat()
        else:
            deadline = self.deadline

        deadline_source: Union[None, str]
        if isinstance(self.deadline_source, NotificationPreviewDeadlineSourceEnum):
            deadline_source = self.deadline_source.value
        else:
            deadline_source = self.deadline_source

        subject = self.subject

        text = self.text

        html = self.html

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "mail_type": mail_type,
                "variant": variant,
                "label": label,
                "audience": audience,
                "notification": notification,
                "enabled": enabled,
                "source": source,
                "step": step,
                "trigger": trigger,
                "recipient": recipient,
                "deadline": deadline,
                "deadline_source": deadline_source,
                "subject": subject,
                "text": text,
                "html": html,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        mail_type = d.pop("mail_type")

        variant = d.pop("variant")

        label = d.pop("label")

        audience = d.pop("audience")

        notification = d.pop("notification")

        enabled = d.pop("enabled")

        source = NotificationPreviewSourceEnum(d.pop("source"))

        def _parse_step(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        step = _parse_step(d.pop("step"))

        def _parse_trigger(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        trigger = _parse_trigger(d.pop("trigger"))

        def _parse_recipient(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        recipient = _parse_recipient(d.pop("recipient"))

        def _parse_deadline(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                deadline_type_0 = isoparse(data)

                return deadline_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        deadline = _parse_deadline(d.pop("deadline"))

        def _parse_deadline_source(data: object) -> Union[None, NotificationPreviewDeadlineSourceEnum]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                deadline_source_type_0 = NotificationPreviewDeadlineSourceEnum(data)

                return deadline_source_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, NotificationPreviewDeadlineSourceEnum], data)

        deadline_source = _parse_deadline_source(d.pop("deadline_source"))

        subject = d.pop("subject")

        text = d.pop("text")

        html = d.pop("html")

        notification_preview = cls(
            key=key,
            mail_type=mail_type,
            variant=variant,
            label=label,
            audience=audience,
            notification=notification,
            enabled=enabled,
            source=source,
            step=step,
            trigger=trigger,
            recipient=recipient,
            deadline=deadline,
            deadline_source=deadline_source,
            subject=subject,
            text=text,
            html=html,
        )

        notification_preview.additional_properties = d
        return notification_preview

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
