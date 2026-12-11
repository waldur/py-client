from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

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
        order (int):
        question_options (list['QuestionOptions']):
        min_value (Union[None, str]): Minimum value allowed for NUMBER, YEAR, and RATING type questions
        max_value (Union[None, str]): Maximum value allowed for NUMBER, YEAR, and RATING type questions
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
    order: int
    question_options: list["QuestionOptions"]
    min_value: Union[None, str]
    max_value: Union[None, str]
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

        order = self.order

        question_options = []
        for question_options_item_data in self.question_options:
            question_options_item = question_options_item_data.to_dict()
            question_options.append(question_options_item)

        min_value: Union[None, str]
        min_value = self.min_value

        max_value: Union[None, str]
        max_value = self.max_value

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
                "order": order,
                "question_options": question_options,
                "min_value": min_value,
                "max_value": max_value,
                "min_selections": min_selections,
                "max_selections": max_selections,
                "rich_text_char_limit": rich_text_char_limit,
                "rich_text_toolbar_level": rich_text_toolbar_level,
                "dependencies_info": dependencies_info,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.question_dependency_info import QuestionDependencyInfo
        from ..models.question_options import QuestionOptions

        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        description = d.pop("description")

        user_guidance = d.pop("user_guidance")

        question_type = QuestionTypeEnum(d.pop("question_type"))

        required = d.pop("required")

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
            order=order,
            question_options=question_options,
            min_value=min_value,
            max_value=max_value,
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
