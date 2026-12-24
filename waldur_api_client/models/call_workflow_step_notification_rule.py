import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.recipient_enum import RecipientEnum
from ..models.trigger_enum import TriggerEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="CallWorkflowStepNotificationRule")


@_attrs_define
class CallWorkflowStepNotificationRule:
    """
    Attributes:
        url (str):
        uuid (UUID):
        created (datetime.datetime):
        modified (datetime.datetime):
        workflow_step (UUID):
        workflow_step_uuid (UUID):
        step (str): Identifier of the step within its call. Steps the call was seeded with keep the keys of the former
            step catalog.
        call_uuid (UUID):
        trigger (TriggerEnum):
        recipient (RecipientEnum):
        proposal_role_name (Union[None, str]):
        days_before (Union[None, Unset, int]): Only for deadline_approaching: how many days before the step's deadline
            the reminder is sent.
        is_enabled (Union[Unset, bool]):
        notified_proposal_roles (Union[Unset, list[str]]): Only for an applicant audience: names of the proposal roles
            whose holders are notified. Empty notifies the proposal creator and every member of the proposal team.
        proposal_role (Union[None, UUID, Unset]): Only for the proposal_role audience: the call's evaluator role whose
            holders are notified.
        extra_emails (Union[Unset, str]): Comma-separated email addresses copied on every mail the rule sends, whatever
            its audience: a mailbox that does not change from one proposal to the next.
    """

    url: str
    uuid: UUID
    created: datetime.datetime
    modified: datetime.datetime
    workflow_step: UUID
    workflow_step_uuid: UUID
    step: str
    call_uuid: UUID
    trigger: TriggerEnum
    recipient: RecipientEnum
    proposal_role_name: Union[None, str]
    days_before: Union[None, Unset, int] = UNSET
    is_enabled: Union[Unset, bool] = UNSET
    notified_proposal_roles: Union[Unset, list[str]] = UNSET
    proposal_role: Union[None, UUID, Unset] = UNSET
    extra_emails: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        uuid = str(self.uuid)

        created = self.created.isoformat()

        modified = self.modified.isoformat()

        workflow_step = str(self.workflow_step)

        workflow_step_uuid = str(self.workflow_step_uuid)

        step = self.step

        call_uuid = str(self.call_uuid)

        trigger = self.trigger.value

        recipient = self.recipient.value

        proposal_role_name: Union[None, str]
        proposal_role_name = self.proposal_role_name

        days_before: Union[None, Unset, int]
        if isinstance(self.days_before, Unset):
            days_before = UNSET
        else:
            days_before = self.days_before

        is_enabled = self.is_enabled

        notified_proposal_roles: Union[Unset, list[str]] = UNSET
        if not isinstance(self.notified_proposal_roles, Unset):
            notified_proposal_roles = self.notified_proposal_roles

        proposal_role: Union[None, Unset, str]
        if isinstance(self.proposal_role, Unset):
            proposal_role = UNSET
        elif isinstance(self.proposal_role, UUID):
            proposal_role = str(self.proposal_role)
        else:
            proposal_role = self.proposal_role

        extra_emails = self.extra_emails

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "url": url,
                "uuid": uuid,
                "created": created,
                "modified": modified,
                "workflow_step": workflow_step,
                "workflow_step_uuid": workflow_step_uuid,
                "step": step,
                "call_uuid": call_uuid,
                "trigger": trigger,
                "recipient": recipient,
                "proposal_role_name": proposal_role_name,
            }
        )
        if days_before is not UNSET:
            field_dict["days_before"] = days_before
        if is_enabled is not UNSET:
            field_dict["is_enabled"] = is_enabled
        if notified_proposal_roles is not UNSET:
            field_dict["notified_proposal_roles"] = notified_proposal_roles
        if proposal_role is not UNSET:
            field_dict["proposal_role"] = proposal_role
        if extra_emails is not UNSET:
            field_dict["extra_emails"] = extra_emails

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        url = d.pop("url")

        uuid = UUID(d.pop("uuid"))

        created = isoparse(d.pop("created"))

        modified = isoparse(d.pop("modified"))

        workflow_step = UUID(d.pop("workflow_step"))

        workflow_step_uuid = UUID(d.pop("workflow_step_uuid"))

        step = d.pop("step")

        call_uuid = UUID(d.pop("call_uuid"))

        trigger = TriggerEnum(d.pop("trigger"))

        recipient = RecipientEnum(d.pop("recipient"))

        def _parse_proposal_role_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        proposal_role_name = _parse_proposal_role_name(d.pop("proposal_role_name"))

        def _parse_days_before(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        days_before = _parse_days_before(d.pop("days_before", UNSET))

        is_enabled = d.pop("is_enabled", UNSET)

        notified_proposal_roles = cast(list[str], d.pop("notified_proposal_roles", UNSET))

        def _parse_proposal_role(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                proposal_role_type_0 = UUID(data)

                return proposal_role_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        proposal_role = _parse_proposal_role(d.pop("proposal_role", UNSET))

        extra_emails = d.pop("extra_emails", UNSET)

        call_workflow_step_notification_rule = cls(
            url=url,
            uuid=uuid,
            created=created,
            modified=modified,
            workflow_step=workflow_step,
            workflow_step_uuid=workflow_step_uuid,
            step=step,
            call_uuid=call_uuid,
            trigger=trigger,
            recipient=recipient,
            proposal_role_name=proposal_role_name,
            days_before=days_before,
            is_enabled=is_enabled,
            notified_proposal_roles=notified_proposal_roles,
            proposal_role=proposal_role,
            extra_emails=extra_emails,
        )

        call_workflow_step_notification_rule.additional_properties = d
        return call_workflow_step_notification_rule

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
