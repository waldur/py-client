from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CallNotificationOverrideRequest")


@_attrs_define
class CallNotificationOverrideRequest:
    """
    Attributes:
        mail_type (str):
        subject (str):
        body_text (str):
        variant (Union[Unset, str]):
        step (Union[None, Unset, str]): Key of the step whose mail this words, for the step mail only; empty for the
            call's wording of every step.
        body_html (Union[Unset, str]):
        enabled (Union[Unset, bool]):
    """

    mail_type: str
    subject: str
    body_text: str
    variant: Union[Unset, str] = UNSET
    step: Union[None, Unset, str] = UNSET
    body_html: Union[Unset, str] = UNSET
    enabled: Union[Unset, bool] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mail_type = self.mail_type

        subject = self.subject

        body_text = self.body_text

        variant = self.variant

        step: Union[None, Unset, str]
        if isinstance(self.step, Unset):
            step = UNSET
        else:
            step = self.step

        body_html = self.body_html

        enabled = self.enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "mail_type": mail_type,
                "subject": subject,
                "body_text": body_text,
            }
        )
        if variant is not UNSET:
            field_dict["variant"] = variant
        if step is not UNSET:
            field_dict["step"] = step
        if body_html is not UNSET:
            field_dict["body_html"] = body_html
        if enabled is not UNSET:
            field_dict["enabled"] = enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        mail_type = d.pop("mail_type")

        subject = d.pop("subject")

        body_text = d.pop("body_text")

        variant = d.pop("variant", UNSET)

        def _parse_step(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        step = _parse_step(d.pop("step", UNSET))

        body_html = d.pop("body_html", UNSET)

        enabled = d.pop("enabled", UNSET)

        call_notification_override_request = cls(
            mail_type=mail_type,
            subject=subject,
            body_text=body_text,
            variant=variant,
            step=step,
            body_html=body_html,
            enabled=enabled,
        )

        call_notification_override_request.additional_properties = d
        return call_notification_override_request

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
