from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.outcome_enum import OutcomeEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="CompleteWorkflowStepRequest")


@_attrs_define
class CompleteWorkflowStepRequest:
    """
    Attributes:
        step_uuid (UUID): UUID of the workflow step instance the client believes is active. Used to detect concurrent
            step transitions.
        outcome (OutcomeEnum):
        outcome_reason (Union[Unset, str]): Explanation for the outcome. Default: ''.
        internal_notes (Union[Unset, str]): Internal notes captured by the call-management team. Stored on the step
            instance and never returned to applicants. Default: ''.
        override_budget (Union[Unset, bool]): Approve the award although it exceeds what remains of the call's budget.
            Needs budget_override_reason. On a call enforcing its budget strictly, only staff may override. Default: False.
        budget_override_reason (Union[Unset, str]): Why the budget is overridden; recorded on the proposal's log.
            Default: ''.
        evaluation_track (Union[Unset, str]): On a step that assigns evaluation tracks: key of the one the proposal
            takes. The default track when left out. Default: ''.
        gate_override_reason (Union[Unset, str]): Completes the step without all the contributions it asks for, or
            without the approvals of its contribution, for this reason; reviews still open are closed. For the call's
            managers and organizers, and staff. Ignored when nothing is missing. Default: ''.
        declined_awarded_resources (Union[Unset, list[UUID]]): Award response only, in accepting the award: the awarded
            items the applicant declines. Each must be on a call offering that applicants may decline (optional_to_accept);
            every other such item is accepted. A declined item is not provisioned.
    """

    step_uuid: UUID
    outcome: OutcomeEnum
    outcome_reason: Union[Unset, str] = ""
    internal_notes: Union[Unset, str] = ""
    override_budget: Union[Unset, bool] = False
    budget_override_reason: Union[Unset, str] = ""
    evaluation_track: Union[Unset, str] = ""
    gate_override_reason: Union[Unset, str] = ""
    declined_awarded_resources: Union[Unset, list[UUID]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        step_uuid = str(self.step_uuid)

        outcome = self.outcome.value

        outcome_reason = self.outcome_reason

        internal_notes = self.internal_notes

        override_budget = self.override_budget

        budget_override_reason = self.budget_override_reason

        evaluation_track = self.evaluation_track

        gate_override_reason = self.gate_override_reason

        declined_awarded_resources: Union[Unset, list[str]] = UNSET
        if not isinstance(self.declined_awarded_resources, Unset):
            declined_awarded_resources = []
            for declined_awarded_resources_item_data in self.declined_awarded_resources:
                declined_awarded_resources_item = str(declined_awarded_resources_item_data)
                declined_awarded_resources.append(declined_awarded_resources_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "step_uuid": step_uuid,
                "outcome": outcome,
            }
        )
        if outcome_reason is not UNSET:
            field_dict["outcome_reason"] = outcome_reason
        if internal_notes is not UNSET:
            field_dict["internal_notes"] = internal_notes
        if override_budget is not UNSET:
            field_dict["override_budget"] = override_budget
        if budget_override_reason is not UNSET:
            field_dict["budget_override_reason"] = budget_override_reason
        if evaluation_track is not UNSET:
            field_dict["evaluation_track"] = evaluation_track
        if gate_override_reason is not UNSET:
            field_dict["gate_override_reason"] = gate_override_reason
        if declined_awarded_resources is not UNSET:
            field_dict["declined_awarded_resources"] = declined_awarded_resources

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        step_uuid = UUID(d.pop("step_uuid"))

        outcome = OutcomeEnum(d.pop("outcome"))

        outcome_reason = d.pop("outcome_reason", UNSET)

        internal_notes = d.pop("internal_notes", UNSET)

        override_budget = d.pop("override_budget", UNSET)

        budget_override_reason = d.pop("budget_override_reason", UNSET)

        evaluation_track = d.pop("evaluation_track", UNSET)

        gate_override_reason = d.pop("gate_override_reason", UNSET)

        declined_awarded_resources = []
        _declined_awarded_resources = d.pop("declined_awarded_resources", UNSET)
        for declined_awarded_resources_item_data in _declined_awarded_resources or []:
            declined_awarded_resources_item = UUID(declined_awarded_resources_item_data)

            declined_awarded_resources.append(declined_awarded_resources_item)

        complete_workflow_step_request = cls(
            step_uuid=step_uuid,
            outcome=outcome,
            outcome_reason=outcome_reason,
            internal_notes=internal_notes,
            override_budget=override_budget,
            budget_override_reason=budget_override_reason,
            evaluation_track=evaluation_track,
            gate_override_reason=gate_override_reason,
            declined_awarded_resources=declined_awarded_resources,
        )

        complete_workflow_step_request.additional_properties = d
        return complete_workflow_step_request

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
