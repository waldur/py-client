from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.checklist_operators import ChecklistOperators
from ..models.question_type_enum import QuestionTypeEnum
from ..models.rich_text_toolbar_level_enum import RichTextToolbarLevelEnum

if TYPE_CHECKING:
    from ..models.question_dependency_info import QuestionDependencyInfo
    from ..models.question_options import QuestionOptions


T = TypeVar("T", bound="RepeatingGroupChild")


@_attrs_define
class RepeatingGroupChild:
    """
    Attributes:
        uuid (UUID):
        description (str):
        user_guidance (str): Additional guidance text visible to users when answering and reviewing
        question_type (QuestionTypeEnum):
        required (bool):
        required_when_question (Union[None, UUID]): Question whose answer makes this one required, while it meets
            required_when_operator and required_when_value. Null when no answer does. The question is shown either way. One
            of the same group is read in each row, a top-level one for every row.
        required_when_operator (ChecklistOperators):
        required_when_value (Any):
        order (int):
        question_options (list['QuestionOptions']):
        min_value (Union[None, str]): Minimum value allowed for NUMBER, YEAR, and RATING type questions
        max_value (Union[None, str]): Maximum value allowed for NUMBER, YEAR, and RATING type questions
        step_value (Union[None, str]): Step between the answers a NUMBER or RATING question takes: an answer less
            min_value (0 without one) is a whole number of steps. 0.5 takes half points.
        integer_only (bool): Accept only whole numbers as answers to a NUMBER question.
        min_length (Union[None, int]): Fewest characters an answer to a TEXT_INPUT or TEXT_AREA question may have. A
            blank answer is no answer, so it is not held to it.
        max_length (Union[None, int]): Most characters an answer to a TEXT_INPUT or TEXT_AREA question may have.
        min_selections (Union[None, int]): Fewest options a required MULTI_SELECT question needs to count as answered.
            Fewer may be saved while the form is a draft.
        max_selections (Union[None, int]): Most options a MULTI_SELECT answer may choose.
        rich_text_char_limit (Union[None, int]): Maximum number of characters allowed in RICH_TEXT type answers. If not
            set, no limit is enforced.
        rich_text_toolbar_level (RichTextToolbarLevelEnum):
        dependencies_info (Union['QuestionDependencyInfo', None]):
    """

    uuid: UUID
    description: str
    user_guidance: str
    question_type: QuestionTypeEnum
    required: bool
    required_when_question: Union[None, UUID]
    required_when_operator: ChecklistOperators
    required_when_value: Any
    order: int
    question_options: list["QuestionOptions"]
    min_value: Union[None, str]
    max_value: Union[None, str]
    step_value: Union[None, str]
    integer_only: bool
    min_length: Union[None, int]
    max_length: Union[None, int]
    min_selections: Union[None, int]
    max_selections: Union[None, int]
    rich_text_char_limit: Union[None, int]
    rich_text_toolbar_level: RichTextToolbarLevelEnum
    dependencies_info: Union["QuestionDependencyInfo", None]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.question_dependency_info import QuestionDependencyInfo

        uuid = str(self.uuid)

        description = self.description

        user_guidance = self.user_guidance

        question_type = self.question_type.value

        required = self.required

        required_when_question: Union[None, str]
        if isinstance(self.required_when_question, UUID):
            required_when_question = str(self.required_when_question)
        else:
            required_when_question = self.required_when_question

        required_when_operator = self.required_when_operator.value

        required_when_value = self.required_when_value

        order = self.order

        question_options = []
        for question_options_item_data in self.question_options:
            question_options_item = question_options_item_data.to_dict()
            question_options.append(question_options_item)

        min_value: Union[None, str]
        min_value = self.min_value

        max_value: Union[None, str]
        max_value = self.max_value

        step_value: Union[None, str]
        step_value = self.step_value

        integer_only = self.integer_only

        min_length: Union[None, int]
        min_length = self.min_length

        max_length: Union[None, int]
        max_length = self.max_length

        min_selections: Union[None, int]
        min_selections = self.min_selections

        max_selections: Union[None, int]
        max_selections = self.max_selections

        rich_text_char_limit: Union[None, int]
        rich_text_char_limit = self.rich_text_char_limit

        rich_text_toolbar_level = self.rich_text_toolbar_level.value

        dependencies_info: Union[None, dict[str, Any]]
        if isinstance(self.dependencies_info, QuestionDependencyInfo):
            dependencies_info = self.dependencies_info.to_dict()
        else:
            dependencies_info = self.dependencies_info

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "description": description,
                "user_guidance": user_guidance,
                "question_type": question_type,
                "required": required,
                "required_when_question": required_when_question,
                "required_when_operator": required_when_operator,
                "required_when_value": required_when_value,
                "order": order,
                "question_options": question_options,
                "min_value": min_value,
                "max_value": max_value,
                "step_value": step_value,
                "integer_only": integer_only,
                "min_length": min_length,
                "max_length": max_length,
                "min_selections": min_selections,
                "max_selections": max_selections,
                "rich_text_char_limit": rich_text_char_limit,
                "rich_text_toolbar_level": rich_text_toolbar_level,
                "dependencies_info": dependencies_info,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.question_dependency_info import QuestionDependencyInfo
        from ..models.question_options import QuestionOptions

        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        description = d.pop("description")

        user_guidance = d.pop("user_guidance")

        question_type = QuestionTypeEnum(d.pop("question_type"))

        required = d.pop("required")

        def _parse_required_when_question(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                required_when_question_type_0 = UUID(data)

                return required_when_question_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        required_when_question = _parse_required_when_question(d.pop("required_when_question"))

        required_when_operator = ChecklistOperators(d.pop("required_when_operator"))

        required_when_value = d.pop("required_when_value")

        order = d.pop("order")

        question_options = []
        _question_options = d.pop("question_options")
        for question_options_item_data in _question_options:
            question_options_item = QuestionOptions.from_dict(question_options_item_data)

            question_options.append(question_options_item)

        def _parse_min_value(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        min_value = _parse_min_value(d.pop("min_value"))

        def _parse_max_value(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        max_value = _parse_max_value(d.pop("max_value"))

        def _parse_step_value(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        step_value = _parse_step_value(d.pop("step_value"))

        integer_only = d.pop("integer_only")

        def _parse_min_length(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        min_length = _parse_min_length(d.pop("min_length"))

        def _parse_max_length(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        max_length = _parse_max_length(d.pop("max_length"))

        def _parse_min_selections(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        min_selections = _parse_min_selections(d.pop("min_selections"))

        def _parse_max_selections(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        max_selections = _parse_max_selections(d.pop("max_selections"))

        def _parse_rich_text_char_limit(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        rich_text_char_limit = _parse_rich_text_char_limit(d.pop("rich_text_char_limit"))

        rich_text_toolbar_level = RichTextToolbarLevelEnum(d.pop("rich_text_toolbar_level"))

        def _parse_dependencies_info(data: object) -> Union["QuestionDependencyInfo", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                dependencies_info_type_1 = QuestionDependencyInfo.from_dict(data)

                return dependencies_info_type_1
            except:  # noqa: E722
                pass
            return cast(Union["QuestionDependencyInfo", None], data)

        dependencies_info = _parse_dependencies_info(d.pop("dependencies_info"))

        repeating_group_child = cls(
            uuid=uuid,
            description=description,
            user_guidance=user_guidance,
            question_type=question_type,
            required=required,
            required_when_question=required_when_question,
            required_when_operator=required_when_operator,
            required_when_value=required_when_value,
            order=order,
            question_options=question_options,
            min_value=min_value,
            max_value=max_value,
            step_value=step_value,
            integer_only=integer_only,
            min_length=min_length,
            max_length=max_length,
            min_selections=min_selections,
            max_selections=max_selections,
            rich_text_char_limit=rich_text_char_limit,
            rich_text_toolbar_level=rich_text_toolbar_level,
            dependencies_info=dependencies_info,
        )

        repeating_group_child.additional_properties = d
        return repeating_group_child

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
