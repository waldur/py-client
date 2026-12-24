from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.checklist_completion import ChecklistCompletion
    from ..models.checklist_short import ChecklistShort
    from ..models.question_with_answer import QuestionWithAnswer


T = TypeVar("T", bound="RequestChecklistForm")


@_attrs_define
class RequestChecklistForm:
    """
    Attributes:
        checklist (ChecklistShort):
        completion (Union['ChecklistCompletion', None]): Always null: no request, and so no answers, yet.
        questions (list['QuestionWithAnswer']):
    """

    checklist: "ChecklistShort"
    completion: Union["ChecklistCompletion", None]
    questions: list["QuestionWithAnswer"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.checklist_completion import ChecklistCompletion

        checklist = self.checklist.to_dict()

        completion: Union[None, dict[str, Any]]
        if isinstance(self.completion, ChecklistCompletion):
            completion = self.completion.to_dict()
        else:
            completion = self.completion

        questions = []
        for questions_item_data in self.questions:
            questions_item = questions_item_data.to_dict()
            questions.append(questions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "checklist": checklist,
                "completion": completion,
                "questions": questions,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.checklist_completion import ChecklistCompletion
        from ..models.checklist_short import ChecklistShort
        from ..models.question_with_answer import QuestionWithAnswer

        d = dict(src_dict)
        checklist = ChecklistShort.from_dict(d.pop("checklist"))

        def _parse_completion(data: object) -> Union["ChecklistCompletion", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                completion_type_1 = ChecklistCompletion.from_dict(data)

                return completion_type_1
            except:  # noqa: E722
                pass
            return cast(Union["ChecklistCompletion", None], data)

        completion = _parse_completion(d.pop("completion"))

        questions = []
        _questions = d.pop("questions")
        for questions_item_data in _questions:
            questions_item = QuestionWithAnswer.from_dict(questions_item_data)

            questions.append(questions_item)

        request_checklist_form = cls(
            checklist=checklist,
            completion=completion,
            questions=questions,
        )

        request_checklist_form.additional_properties = d
        return request_checklist_form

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
