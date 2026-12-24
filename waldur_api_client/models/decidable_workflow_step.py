from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.evaluation_track import EvaluationTrack


T = TypeVar("T", bound="DecidableWorkflowStep")


@_attrs_define
class DecidableWorkflowStep:
    """
    Attributes:
        call_step_uuid (UUID):
        step_name (str):
        allowed_outcomes (list[str]):
        continues_on_negative (bool): Whether the proposal goes on after a negative outcome.
        evaluation_tracks (list['EvaluationTrack']): The evaluation tracks the step gives proposals.
        proposal_uuids (list[UUID]): The selected proposals standing on the step.
    """

    call_step_uuid: UUID
    step_name: str
    allowed_outcomes: list[str]
    continues_on_negative: bool
    evaluation_tracks: list["EvaluationTrack"]
    proposal_uuids: list[UUID]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        call_step_uuid = str(self.call_step_uuid)

        step_name = self.step_name

        allowed_outcomes = self.allowed_outcomes

        continues_on_negative = self.continues_on_negative

        evaluation_tracks = []
        for evaluation_tracks_item_data in self.evaluation_tracks:
            evaluation_tracks_item = evaluation_tracks_item_data.to_dict()
            evaluation_tracks.append(evaluation_tracks_item)

        proposal_uuids = []
        for proposal_uuids_item_data in self.proposal_uuids:
            proposal_uuids_item = str(proposal_uuids_item_data)
            proposal_uuids.append(proposal_uuids_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "call_step_uuid": call_step_uuid,
                "step_name": step_name,
                "allowed_outcomes": allowed_outcomes,
                "continues_on_negative": continues_on_negative,
                "evaluation_tracks": evaluation_tracks,
                "proposal_uuids": proposal_uuids,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.evaluation_track import EvaluationTrack

        d = dict(src_dict)
        call_step_uuid = UUID(d.pop("call_step_uuid"))

        step_name = d.pop("step_name")

        allowed_outcomes = cast(list[str], d.pop("allowed_outcomes"))

        continues_on_negative = d.pop("continues_on_negative")

        evaluation_tracks = []
        _evaluation_tracks = d.pop("evaluation_tracks")
        for evaluation_tracks_item_data in _evaluation_tracks:
            evaluation_tracks_item = EvaluationTrack.from_dict(evaluation_tracks_item_data)

            evaluation_tracks.append(evaluation_tracks_item)

        proposal_uuids = []
        _proposal_uuids = d.pop("proposal_uuids")
        for proposal_uuids_item_data in _proposal_uuids:
            proposal_uuids_item = UUID(proposal_uuids_item_data)

            proposal_uuids.append(proposal_uuids_item)

        decidable_workflow_step = cls(
            call_step_uuid=call_step_uuid,
            step_name=step_name,
            allowed_outcomes=allowed_outcomes,
            continues_on_negative=continues_on_negative,
            evaluation_tracks=evaluation_tracks,
            proposal_uuids=proposal_uuids,
        )

        decidable_workflow_step.additional_properties = d
        return decidable_workflow_step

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
