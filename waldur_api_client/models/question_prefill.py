from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.question_prefill_answer_data import QuestionPrefillAnswerData


T = TypeVar("T", bound="QuestionPrefill")


@_attrs_define
class QuestionPrefill:
    """
    Attributes:
        answer_data (QuestionPrefillAnswerData): The answer to start from, as the question's own answer is stored.
        step_name (str): Name of the earlier step the answer was given at.
    """

    answer_data: "QuestionPrefillAnswerData"
    step_name: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        answer_data = self.answer_data.to_dict()

        step_name = self.step_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "answer_data": answer_data,
                "step_name": step_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.question_prefill_answer_data import QuestionPrefillAnswerData

        d = dict(src_dict)
        answer_data = QuestionPrefillAnswerData.from_dict(d.pop("answer_data"))

        step_name = d.pop("step_name")

        question_prefill = cls(
            answer_data=answer_data,
            step_name=step_name,
        )

        question_prefill.additional_properties = d
        return question_prefill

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
