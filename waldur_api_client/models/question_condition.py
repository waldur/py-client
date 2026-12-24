from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.question_condition_required_value import QuestionConditionRequiredValue


T = TypeVar("T", bound="QuestionCondition")


@_attrs_define
class QuestionCondition:
    """
    Attributes:
        question_uuid (UUID): UUID (hex) of the question this condition depends on. Match the parent by it: descriptions
            need not be unique.
        question_description (str): Description of the question this condition depends on, for display. Empty for a
            question of another form.
        operator (str): Empty for a condition on a question of another form.
        required_value (QuestionConditionRequiredValue): Null for a condition on a question of another form.
        is_met (Union[None, bool]): Whether a condition on a question of another form, an earlier step's, is met: that
            form's answers are not in this response. Null for a question of this form, whose answers decide.
    """

    question_uuid: UUID
    question_description: str
    operator: str
    required_value: "QuestionConditionRequiredValue"
    is_met: Union[None, bool]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        question_uuid = str(self.question_uuid)

        question_description = self.question_description

        operator = self.operator

        required_value = self.required_value.to_dict()

        is_met: Union[None, bool]
        is_met = self.is_met

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "question_uuid": question_uuid,
                "question_description": question_description,
                "operator": operator,
                "required_value": required_value,
                "is_met": is_met,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.question_condition_required_value import QuestionConditionRequiredValue

        d = dict(src_dict)
        question_uuid = UUID(d.pop("question_uuid"))

        question_description = d.pop("question_description")

        operator = d.pop("operator")

        required_value = QuestionConditionRequiredValue.from_dict(d.pop("required_value"))

        def _parse_is_met(data: object) -> Union[None, bool]:
            if data is None:
                return data
            return cast(Union[None, bool], data)

        is_met = _parse_is_met(d.pop("is_met"))

        question_condition = cls(
            question_uuid=question_uuid,
            question_description=question_description,
            operator=operator,
            required_value=required_value,
            is_met=is_met,
        )

        question_condition.additional_properties = d
        return question_condition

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
