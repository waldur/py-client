from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.answer import Answer


T = TypeVar("T", bound="AnswerConflict")


@_attrs_define
class AnswerConflict:
    """
    Attributes:
        question_uuid (UUID):
        existing_answer (Union['Answer', None]): The answer as it is now, as the checklist shows it, with who saved it.
            Null when it was cleared.
    """

    question_uuid: UUID
    existing_answer: Union["Answer", None]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.answer import Answer

        question_uuid = str(self.question_uuid)

        existing_answer: Union[None, dict[str, Any]]
        if isinstance(self.existing_answer, Answer):
            existing_answer = self.existing_answer.to_dict()
        else:
            existing_answer = self.existing_answer

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "question_uuid": question_uuid,
                "existing_answer": existing_answer,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.answer import Answer

        d = dict(src_dict)
        question_uuid = UUID(d.pop("question_uuid"))

        def _parse_existing_answer(data: object) -> Union["Answer", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                existing_answer_type_1 = Answer.from_dict(data)

                return existing_answer_type_1
            except:  # noqa: E722
                pass
            return cast(Union["Answer", None], data)

        existing_answer = _parse_existing_answer(d.pop("existing_answer"))

        answer_conflict = cls(
            question_uuid=question_uuid,
            existing_answer=existing_answer,
        )

        answer_conflict.additional_properties = d
        return answer_conflict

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
