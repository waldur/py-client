from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.checklist_completion_reviewer import ChecklistCompletionReviewer
    from ..models.saved_answer_version import SavedAnswerVersion


T = TypeVar("T", bound="ProposalFormAnswerSubmitResponse")


@_attrs_define
class ProposalFormAnswerSubmitResponse:
    """
    Attributes:
        detail (str):
        completion (ChecklistCompletionReviewer):
        answers (list['SavedAnswerVersion']): The version of each answer sent, now it is saved.
    """

    detail: str
    completion: "ChecklistCompletionReviewer"
    answers: list["SavedAnswerVersion"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        detail = self.detail

        completion = self.completion.to_dict()

        answers = []
        for answers_item_data in self.answers:
            answers_item = answers_item_data.to_dict()
            answers.append(answers_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "detail": detail,
                "completion": completion,
                "answers": answers,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.checklist_completion_reviewer import ChecklistCompletionReviewer
        from ..models.saved_answer_version import SavedAnswerVersion

        d = dict(src_dict)
        detail = d.pop("detail")

        completion = ChecklistCompletionReviewer.from_dict(d.pop("completion"))

        answers = []
        _answers = d.pop("answers")
        for answers_item_data in _answers:
            answers_item = SavedAnswerVersion.from_dict(answers_item_data)

            answers.append(answers_item)

        proposal_form_answer_submit_response = cls(
            detail=detail,
            completion=completion,
            answers=answers,
        )

        proposal_form_answer_submit_response.additional_properties = d
        return proposal_form_answer_submit_response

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
