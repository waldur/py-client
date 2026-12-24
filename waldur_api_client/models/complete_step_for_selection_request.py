import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.outcome_enum import OutcomeEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="CompleteStepForSelectionRequest")


@_attrs_define
class CompleteStepForSelectionRequest:
    """
    Attributes:
        proposal_uuids (list[UUID]): The proposals of the round to complete the step for, at most 200: they are
            completed within the request. Send a larger selection in parts.
        step_uuid (Union[Unset, UUID]): UUID of the assessment step to complete. Either this or step.
        step (Union[Unset, str]): Key of the assessment step to complete, such as scientific_review. Either this or
            step_uuid.
        outcome (Union[Unset, OutcomeEnum]):
        outcome_reason (Union[Unset, str]): Explanation for the outcome, recorded on each proposal. Default: ''.
        gate_override_reason (Union[Unset, str]): Completes the step also on proposals without all the contributions or
            approvals it asks for, for this reason, recorded on each. A proposal with no work submitted is still refused.
            Default: ''.
        due_at (Union[None, Unset, datetime.datetime]): When the steps the proposals go on to are due, for these
            proposals alone: in place of the steps' duration and the round's due date for them. Left out, they are due 7
            calendar days from now, and lapse then like any other deadline -- even a step that would otherwise have no
            deadline at all.
    """

    proposal_uuids: list[UUID]
    step_uuid: Union[Unset, UUID] = UNSET
    step: Union[Unset, str] = UNSET
    outcome: Union[Unset, OutcomeEnum] = UNSET
    outcome_reason: Union[Unset, str] = ""
    gate_override_reason: Union[Unset, str] = ""
    due_at: Union[None, Unset, datetime.datetime] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        proposal_uuids = []
        for proposal_uuids_item_data in self.proposal_uuids:
            proposal_uuids_item = str(proposal_uuids_item_data)
            proposal_uuids.append(proposal_uuids_item)

        step_uuid: Union[Unset, str] = UNSET
        if not isinstance(self.step_uuid, Unset):
            step_uuid = str(self.step_uuid)

        step = self.step

        outcome: Union[Unset, str] = UNSET
        if not isinstance(self.outcome, Unset):
            outcome = self.outcome.value

        outcome_reason = self.outcome_reason

        gate_override_reason = self.gate_override_reason

        due_at: Union[None, Unset, str]
        if isinstance(self.due_at, Unset):
            due_at = UNSET
        elif isinstance(self.due_at, datetime.datetime):
            due_at = self.due_at.isoformat()
        else:
            due_at = self.due_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "proposal_uuids": proposal_uuids,
            }
        )
        if step_uuid is not UNSET:
            field_dict["step_uuid"] = step_uuid
        if step is not UNSET:
            field_dict["step"] = step
        if outcome is not UNSET:
            field_dict["outcome"] = outcome
        if outcome_reason is not UNSET:
            field_dict["outcome_reason"] = outcome_reason
        if gate_override_reason is not UNSET:
            field_dict["gate_override_reason"] = gate_override_reason
        if due_at is not UNSET:
            field_dict["due_at"] = due_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        proposal_uuids = []
        _proposal_uuids = d.pop("proposal_uuids")
        for proposal_uuids_item_data in _proposal_uuids:
            proposal_uuids_item = UUID(proposal_uuids_item_data)

            proposal_uuids.append(proposal_uuids_item)

        _step_uuid = d.pop("step_uuid", UNSET)
        step_uuid: Union[Unset, UUID]
        if isinstance(_step_uuid, Unset):
            step_uuid = UNSET
        else:
            step_uuid = UUID(_step_uuid)

        step = d.pop("step", UNSET)

        _outcome = d.pop("outcome", UNSET)
        outcome: Union[Unset, OutcomeEnum]
        if isinstance(_outcome, Unset):
            outcome = UNSET
        else:
            outcome = OutcomeEnum(_outcome)

        outcome_reason = d.pop("outcome_reason", UNSET)

        gate_override_reason = d.pop("gate_override_reason", UNSET)

        def _parse_due_at(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                due_at_type_0 = isoparse(data)

                return due_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        due_at = _parse_due_at(d.pop("due_at", UNSET))

        complete_step_for_selection_request = cls(
            proposal_uuids=proposal_uuids,
            step_uuid=step_uuid,
            step=step,
            outcome=outcome,
            outcome_reason=outcome_reason,
            gate_override_reason=gate_override_reason,
            due_at=due_at,
        )

        complete_step_for_selection_request.additional_properties = d
        return complete_step_for_selection_request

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
