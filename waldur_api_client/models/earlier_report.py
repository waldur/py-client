import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.technical_assessment_answer import TechnicalAssessmentAnswer


T = TypeVar("T", bound="EarlierReport")


@_attrs_define
class EarlierReport:
    """
    Attributes:
        step_name (str):
        completed_on (Union[None, datetime.date]): The day the earlier step was completed.
        answers (list['TechnicalAssessmentAnswer']): The earlier report's answers, files left out; empty when it had
            none.
        decision_feedback (str): The feedback given with the earlier decision.
        decision_outcome (Union[None, Unset, str]): How the earlier proposal was decided.
    """

    step_name: str
    completed_on: Union[None, datetime.date]
    answers: list["TechnicalAssessmentAnswer"]
    decision_feedback: str
    decision_outcome: Union[None, Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        step_name = self.step_name

        completed_on: Union[None, str]
        if isinstance(self.completed_on, datetime.date):
            completed_on = self.completed_on.isoformat()
        else:
            completed_on = self.completed_on

        answers = []
        for answers_item_data in self.answers:
            answers_item = answers_item_data.to_dict()
            answers.append(answers_item)

        decision_feedback = self.decision_feedback

        decision_outcome: Union[None, Unset, str]
        if isinstance(self.decision_outcome, Unset):
            decision_outcome = UNSET
        else:
            decision_outcome = self.decision_outcome

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "step_name": step_name,
                "completed_on": completed_on,
                "answers": answers,
                "decision_feedback": decision_feedback,
            }
        )
        if decision_outcome is not UNSET:
            field_dict["decision_outcome"] = decision_outcome

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.technical_assessment_answer import TechnicalAssessmentAnswer

        d = dict(src_dict)
        step_name = d.pop("step_name")

        def _parse_completed_on(data: object) -> Union[None, datetime.date]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_on_type_0 = isoparse(data).date()

                return completed_on_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.date], data)

        completed_on = _parse_completed_on(d.pop("completed_on"))

        answers = []
        _answers = d.pop("answers")
        for answers_item_data in _answers:
            answers_item = TechnicalAssessmentAnswer.from_dict(answers_item_data)

            answers.append(answers_item)

        decision_feedback = d.pop("decision_feedback")

        def _parse_decision_outcome(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        decision_outcome = _parse_decision_outcome(d.pop("decision_outcome", UNSET))

        earlier_report = cls(
            step_name=step_name,
            completed_on=completed_on,
            answers=answers,
            decision_feedback=decision_feedback,
            decision_outcome=decision_outcome,
        )

        earlier_report.additional_properties = d
        return earlier_report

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
