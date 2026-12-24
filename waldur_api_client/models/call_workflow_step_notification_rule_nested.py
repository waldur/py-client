from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.recipient_enum import RecipientEnum
from ..models.trigger_enum import TriggerEnum

T = TypeVar("T", bound="CallWorkflowStepNotificationRuleNested")


@_attrs_define
class CallWorkflowStepNotificationRuleNested:
    """
    Attributes:
        uuid (UUID):
        trigger (TriggerEnum):
        recipient (RecipientEnum):
        days_before (Union[None, int]): Only for deadline_approaching: how many days before the step's deadline the
            reminder is sent.
        is_enabled (bool):
        notified_proposal_roles (list[str]):
        proposal_role (Union[None, UUID]):
        proposal_role_name (Union[None, str]):
        extra_emails (str): Comma-separated email addresses copied on every mail the rule sends, whatever its audience:
            a mailbox that does not change from one proposal to the next.
    """

    uuid: UUID
    trigger: TriggerEnum
    recipient: RecipientEnum
    days_before: Union[None, int]
    is_enabled: bool
    notified_proposal_roles: list[str]
    proposal_role: Union[None, UUID]
    proposal_role_name: Union[None, str]
    extra_emails: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = str(self.uuid)

        trigger = self.trigger.value

        recipient = self.recipient.value

        days_before: Union[None, int]
        days_before = self.days_before

        is_enabled = self.is_enabled

        notified_proposal_roles = self.notified_proposal_roles

        proposal_role: Union[None, str]
        if isinstance(self.proposal_role, UUID):
            proposal_role = str(self.proposal_role)
        else:
            proposal_role = self.proposal_role

        proposal_role_name: Union[None, str]
        proposal_role_name = self.proposal_role_name

        extra_emails = self.extra_emails

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "trigger": trigger,
                "recipient": recipient,
                "days_before": days_before,
                "is_enabled": is_enabled,
                "notified_proposal_roles": notified_proposal_roles,
                "proposal_role": proposal_role,
                "proposal_role_name": proposal_role_name,
                "extra_emails": extra_emails,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        trigger = TriggerEnum(d.pop("trigger"))

        recipient = RecipientEnum(d.pop("recipient"))

        def _parse_days_before(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        days_before = _parse_days_before(d.pop("days_before"))

        is_enabled = d.pop("is_enabled")

        notified_proposal_roles = cast(list[str], d.pop("notified_proposal_roles"))

        def _parse_proposal_role(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                proposal_role_type_0 = UUID(data)

                return proposal_role_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        proposal_role = _parse_proposal_role(d.pop("proposal_role"))

        def _parse_proposal_role_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        proposal_role_name = _parse_proposal_role_name(d.pop("proposal_role_name"))

        extra_emails = d.pop("extra_emails")

        call_workflow_step_notification_rule_nested = cls(
            uuid=uuid,
            trigger=trigger,
            recipient=recipient,
            days_before=days_before,
            is_enabled=is_enabled,
            notified_proposal_roles=notified_proposal_roles,
            proposal_role=proposal_role,
            proposal_role_name=proposal_role_name,
            extra_emails=extra_emails,
        )

        call_workflow_step_notification_rule_nested.additional_properties = d
        return call_workflow_step_notification_rule_nested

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
