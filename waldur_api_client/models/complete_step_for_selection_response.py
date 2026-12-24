import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

if TYPE_CHECKING:
    from ..models.bulk_step_decision_result import BulkStepDecisionResult


T = TypeVar("T", bound="CompleteStepForSelectionResponse")


@_attrs_define
class CompleteStepForSelectionResponse:
    """
    Attributes:
        step_uuid (UUID):
        step_name (str):
        outcome (str):
        due_at (datetime.datetime): When the steps the completed proposals went on to are due.
        decided_count (int):
        refused_count (int):
        results (list['BulkStepDecisionResult']): What came of each proposal named, in the order named: decided, or
            refused with the reason. Of a proposal the caller may not act on, only its id and the reason are told.
    """

    step_uuid: UUID
    step_name: str
    outcome: str
    due_at: datetime.datetime
    decided_count: int
    refused_count: int
    results: list["BulkStepDecisionResult"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        step_uuid = str(self.step_uuid)

        step_name = self.step_name

        outcome = self.outcome

        due_at = self.due_at.isoformat()

        decided_count = self.decided_count

        refused_count = self.refused_count

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "step_uuid": step_uuid,
                "step_name": step_name,
                "outcome": outcome,
                "due_at": due_at,
                "decided_count": decided_count,
                "refused_count": refused_count,
                "results": results,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.bulk_step_decision_result import BulkStepDecisionResult

        d = dict(src_dict)
        step_uuid = UUID(d.pop("step_uuid"))

        step_name = d.pop("step_name")

        outcome = d.pop("outcome")

        due_at = isoparse(d.pop("due_at"))

        decided_count = d.pop("decided_count")

        refused_count = d.pop("refused_count")

        results = []
        _results = d.pop("results")
        for results_item_data in _results:
            results_item = BulkStepDecisionResult.from_dict(results_item_data)

            results.append(results_item)

        complete_step_for_selection_response = cls(
            step_uuid=step_uuid,
            step_name=step_name,
            outcome=outcome,
            due_at=due_at,
            decided_count=decided_count,
            refused_count=refused_count,
            results=results,
        )

        complete_step_for_selection_response.additional_properties = d
        return complete_step_for_selection_response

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
