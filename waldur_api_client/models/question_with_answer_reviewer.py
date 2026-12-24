from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.autofill_source_enum import AutofillSourceEnum
from ..models.blank_enum import BlankEnum
from ..models.checklist_operators import ChecklistOperators
from ..models.likert_scale_length_enum import LikertScaleLengthEnum
from ..models.question_type_enum import QuestionTypeEnum
from ..models.rich_text_toolbar_level_enum import RichTextToolbarLevelEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.answer import Answer
    from ..models.column_total import ColumnTotal
    from ..models.question_dependency_info import QuestionDependencyInfo
    from ..models.question_prefill import QuestionPrefill
    from ..models.question_with_answer_reviewer_allowed_file_types import QuestionWithAnswerReviewerAllowedFileTypes
    from ..models.question_with_answer_reviewer_allowed_mime_types import QuestionWithAnswerReviewerAllowedMimeTypes
    from ..models.repeating_group_child import RepeatingGroupChild


T = TypeVar("T", bound="QuestionWithAnswerReviewer")


@_attrs_define
class QuestionWithAnswerReviewer:
    """
    Attributes:
        uuid (UUID):
        description (str):
        user_guidance (Union[None, str]):
        question_type (QuestionTypeEnum):
        required (bool):
        required_when_question (Union[None, UUID]): Question whose answer makes this one required, while it meets
            required_when_operator and required_when_value. Null when no answer does. The question is shown either way.
        required_when_operator (ChecklistOperators):
        required_when_value (Any):
        sum_of (list[UUID]): Questions of the same checklist whose answers this NUMBER question adds up: NUMBER, RATING,
            or SINGLE_SELECT questions whose options are all numbers. Its answer is worked out whenever one of them is
            saved, and cannot be given directly. Empty for a question answered as usual.
        order (int):
        existing_answer (Union['Answer', None]):
        question_options (Union[None, list[Any]]):
        min_items (Union[None, int]): Fewest rows a REPEATING_GROUP answer may have. A required group needs at least one
            row either way.
        max_items (Union[None, int]): Most rows a REPEATING_GROUP answer may have.
        column_totals (list['ColumnTotal']): Limits on the sum of a number column of a REPEATING_GROUP.
        unique_columns (list[str]): UUIDs of questions of a REPEATING_GROUP whose answers must differ from row to row.
        children (list['RepeatingGroupChild']): The questions of a repeating group, one column each. Empty for any other
            question.
        section (Union[None, UUID]): SECTION type question the question is shown under.
        min_value (Union[None, str]): Minimum value allowed for NUMBER, YEAR, and RATING type questions
        max_value (Union[None, str]): Maximum value allowed for NUMBER, YEAR, and RATING type questions
        step_value (Union[None, str]): Step between the answers a NUMBER or RATING question takes: an answer less
            min_value (0 without one) is a whole number of steps. 0.5 takes half points.
        integer_only (bool): Accept only whole numbers as answers to a NUMBER question.
        min_length (Union[None, int]): Fewest characters an answer to a TEXT_INPUT or TEXT_AREA question may have. A
            blank answer is no answer, so it is not held to it.
        max_length (Union[None, int]): Most characters an answer to a TEXT_INPUT or TEXT_AREA question may have.
        allowed_file_types (QuestionWithAnswerReviewerAllowedFileTypes): List of allowed file extensions (e.g., ['.pdf',
            '.doc', '.docx']). If empty, all file types are allowed.
        allowed_mime_types (QuestionWithAnswerReviewerAllowedMimeTypes): List of allowed MIME types (e.g.,
            ['application/pdf', 'application/msword']). If empty, MIME type validation is not enforced. When both extensions
            and MIME types are specified, files must match both criteria for security.
        max_file_size_mb (Union[None, int]): Maximum file size in megabytes. If not set, no size limit is enforced.
        max_files_count (Union[None, int]): Maximum number of files allowed for MULTIPLE_FILES type questions. If not
            set, no count limit is enforced.
        max_pdf_pages (Union[None, int]): Most pages a PDF uploaded to a FILE or MULTIPLE_FILES question may have. Only
            for questions that accept PDF files alone.
        min_files_count (Union[None, int]): Fewest files a required MULTIPLE_FILES question needs to count as answered.
            Fewer may be saved while the form is a draft.
        min_selections (Union[None, int]): Fewest options a required MULTI_SELECT question needs to count as answered.
            Fewer may be saved while the form is a draft.
        max_selections (Union[None, int]): Most options a MULTI_SELECT answer may choose.
        likert_scale_length (Union[LikertScaleLengthEnum, None]): Number of points on the Likert scale (3, 5, or 7).
            Required for LIKERT type questions.
        likert_low_label (str): Label for the lowest point on the Likert scale (e.g. 'Strongly disagree'). Optional.
        likert_high_label (str): Label for the highest point on the Likert scale (e.g. 'Strongly agree'). Optional.
        likert_allow_na (bool): Allow respondents to choose 'N/A' as an answer for LIKERT type questions.
        rich_text_char_limit (Union[None, int]): Maximum number of characters allowed in RICH_TEXT type answers. If not
            set, no limit is enforced.
        rich_text_toolbar_level (RichTextToolbarLevelEnum):
        export_alias (str): Column header of the question's answers in exports, in place of its text. Unique within the
            checklist.
        autofill_source (AutofillSourceEnum):
        autofill_value (Union[None, str]): The requesting user's profile value the question's autofill source names, to
            suggest as the answer. Null when the question has no autofill source or an answer, or the value is empty.
        prefill (Union['QuestionPrefill', None]): The answer an earlier step gave, to start this question from. Null
            unless an earlier answer is set to start the question, it has no answer yet and the requesting user fills in the
            form.
        hidden_from_applicant (bool): Keep the question's answers from the applicant team, such as a confidential note
            to the call team in an evaluation form. On a section it applies to every question in it.
        dependencies_info (Union['QuestionDependencyInfo', None]):
        operator (Union[BlankEnum, ChecklistOperators, Unset]):
        review_answer_value (Union[Unset, Any]):
        always_requires_review (Union[Unset, bool]): This question always requires review regardless of answer
    """

    uuid: UUID
    description: str
    user_guidance: Union[None, str]
    question_type: QuestionTypeEnum
    required: bool
    required_when_question: Union[None, UUID]
    required_when_operator: ChecklistOperators
    required_when_value: Any
    sum_of: list[UUID]
    order: int
    existing_answer: Union["Answer", None]
    question_options: Union[None, list[Any]]
    min_items: Union[None, int]
    max_items: Union[None, int]
    column_totals: list["ColumnTotal"]
    unique_columns: list[str]
    children: list["RepeatingGroupChild"]
    section: Union[None, UUID]
    min_value: Union[None, str]
    max_value: Union[None, str]
    step_value: Union[None, str]
    integer_only: bool
    min_length: Union[None, int]
    max_length: Union[None, int]
    allowed_file_types: "QuestionWithAnswerReviewerAllowedFileTypes"
    allowed_mime_types: "QuestionWithAnswerReviewerAllowedMimeTypes"
    max_file_size_mb: Union[None, int]
    max_files_count: Union[None, int]
    max_pdf_pages: Union[None, int]
    min_files_count: Union[None, int]
    min_selections: Union[None, int]
    max_selections: Union[None, int]
    likert_scale_length: Union[LikertScaleLengthEnum, None]
    likert_low_label: str
    likert_high_label: str
    likert_allow_na: bool
    rich_text_char_limit: Union[None, int]
    rich_text_toolbar_level: RichTextToolbarLevelEnum
    export_alias: str
    autofill_source: AutofillSourceEnum
    autofill_value: Union[None, str]
    prefill: Union["QuestionPrefill", None]
    hidden_from_applicant: bool
    dependencies_info: Union["QuestionDependencyInfo", None]
    operator: Union[BlankEnum, ChecklistOperators, Unset] = UNSET
    review_answer_value: Union[Unset, Any] = UNSET
    always_requires_review: Union[Unset, bool] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.answer import Answer
        from ..models.question_dependency_info import QuestionDependencyInfo
        from ..models.question_prefill import QuestionPrefill

        uuid = str(self.uuid)

        description = self.description

        user_guidance: Union[None, str]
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

        sum_of = []
        for sum_of_item_data in self.sum_of:
            sum_of_item = str(sum_of_item_data)
            sum_of.append(sum_of_item)

        order = self.order

        existing_answer: Union[None, dict[str, Any]]
        if isinstance(self.existing_answer, Answer):
            existing_answer = self.existing_answer.to_dict()
        else:
            existing_answer = self.existing_answer

        question_options: Union[None, list[Any]]
        if isinstance(self.question_options, list):
            question_options = self.question_options

        else:
            question_options = self.question_options

        min_items: Union[None, int]
        min_items = self.min_items

        max_items: Union[None, int]
        max_items = self.max_items

        column_totals = []
        for column_totals_item_data in self.column_totals:
            column_totals_item = column_totals_item_data.to_dict()
            column_totals.append(column_totals_item)

        unique_columns = self.unique_columns

        children = []
        for children_item_data in self.children:
            children_item = children_item_data.to_dict()
            children.append(children_item)

        section: Union[None, str]
        if isinstance(self.section, UUID):
            section = str(self.section)
        else:
            section = self.section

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

        allowed_file_types = self.allowed_file_types.to_dict()

        allowed_mime_types = self.allowed_mime_types.to_dict()

        max_file_size_mb: Union[None, int]
        max_file_size_mb = self.max_file_size_mb

        max_files_count: Union[None, int]
        max_files_count = self.max_files_count

        max_pdf_pages: Union[None, int]
        max_pdf_pages = self.max_pdf_pages

        min_files_count: Union[None, int]
        min_files_count = self.min_files_count

        min_selections: Union[None, int]
        min_selections = self.min_selections

        max_selections: Union[None, int]
        max_selections = self.max_selections

        likert_scale_length: Union[None, int]
        if isinstance(self.likert_scale_length, LikertScaleLengthEnum):
            likert_scale_length = self.likert_scale_length.value
        else:
            likert_scale_length = self.likert_scale_length

        likert_low_label = self.likert_low_label

        likert_high_label = self.likert_high_label

        likert_allow_na = self.likert_allow_na

        rich_text_char_limit: Union[None, int]
        rich_text_char_limit = self.rich_text_char_limit

        rich_text_toolbar_level = self.rich_text_toolbar_level.value

        export_alias = self.export_alias

        autofill_source = self.autofill_source.value

        autofill_value: Union[None, str]
        autofill_value = self.autofill_value

        prefill: Union[None, dict[str, Any]]
        if isinstance(self.prefill, QuestionPrefill):
            prefill = self.prefill.to_dict()
        else:
            prefill = self.prefill

        hidden_from_applicant = self.hidden_from_applicant

        dependencies_info: Union[None, dict[str, Any]]
        if isinstance(self.dependencies_info, QuestionDependencyInfo):
            dependencies_info = self.dependencies_info.to_dict()
        else:
            dependencies_info = self.dependencies_info

        operator: Union[Unset, str]
        if isinstance(self.operator, Unset):
            operator = UNSET
        elif isinstance(self.operator, ChecklistOperators):
            operator = self.operator.value
        else:
            operator = self.operator.value

        review_answer_value = self.review_answer_value

        always_requires_review = self.always_requires_review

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
                "sum_of": sum_of,
                "order": order,
                "existing_answer": existing_answer,
                "question_options": question_options,
                "min_items": min_items,
                "max_items": max_items,
                "column_totals": column_totals,
                "unique_columns": unique_columns,
                "children": children,
                "section": section,
                "min_value": min_value,
                "max_value": max_value,
                "step_value": step_value,
                "integer_only": integer_only,
                "min_length": min_length,
                "max_length": max_length,
                "allowed_file_types": allowed_file_types,
                "allowed_mime_types": allowed_mime_types,
                "max_file_size_mb": max_file_size_mb,
                "max_files_count": max_files_count,
                "max_pdf_pages": max_pdf_pages,
                "min_files_count": min_files_count,
                "min_selections": min_selections,
                "max_selections": max_selections,
                "likert_scale_length": likert_scale_length,
                "likert_low_label": likert_low_label,
                "likert_high_label": likert_high_label,
                "likert_allow_na": likert_allow_na,
                "rich_text_char_limit": rich_text_char_limit,
                "rich_text_toolbar_level": rich_text_toolbar_level,
                "export_alias": export_alias,
                "autofill_source": autofill_source,
                "autofill_value": autofill_value,
                "prefill": prefill,
                "hidden_from_applicant": hidden_from_applicant,
                "dependencies_info": dependencies_info,
            }
        )
        if operator is not UNSET:
            field_dict["operator"] = operator
        if review_answer_value is not UNSET:
            field_dict["review_answer_value"] = review_answer_value
        if always_requires_review is not UNSET:
            field_dict["always_requires_review"] = always_requires_review

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.answer import Answer
        from ..models.column_total import ColumnTotal
        from ..models.question_dependency_info import QuestionDependencyInfo
        from ..models.question_prefill import QuestionPrefill
        from ..models.question_with_answer_reviewer_allowed_file_types import QuestionWithAnswerReviewerAllowedFileTypes
        from ..models.question_with_answer_reviewer_allowed_mime_types import QuestionWithAnswerReviewerAllowedMimeTypes
        from ..models.repeating_group_child import RepeatingGroupChild

        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        description = d.pop("description")

        def _parse_user_guidance(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        user_guidance = _parse_user_guidance(d.pop("user_guidance"))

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

        sum_of = []
        _sum_of = d.pop("sum_of")
        for sum_of_item_data in _sum_of:
            sum_of_item = UUID(sum_of_item_data)

            sum_of.append(sum_of_item)

        order = d.pop("order")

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

        def _parse_question_options(data: object) -> Union[None, list[Any]]:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                question_options_type_0 = cast(list[Any], data)

                return question_options_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, list[Any]], data)

        question_options = _parse_question_options(d.pop("question_options"))

        def _parse_min_items(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        min_items = _parse_min_items(d.pop("min_items"))

        def _parse_max_items(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        max_items = _parse_max_items(d.pop("max_items"))

        column_totals = []
        _column_totals = d.pop("column_totals")
        for column_totals_item_data in _column_totals:
            column_totals_item = ColumnTotal.from_dict(column_totals_item_data)

            column_totals.append(column_totals_item)

        unique_columns = cast(list[str], d.pop("unique_columns"))

        children = []
        _children = d.pop("children")
        for children_item_data in _children:
            children_item = RepeatingGroupChild.from_dict(children_item_data)

            children.append(children_item)

        def _parse_section(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                section_type_0 = UUID(data)

                return section_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        section = _parse_section(d.pop("section"))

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

        allowed_file_types = QuestionWithAnswerReviewerAllowedFileTypes.from_dict(d.pop("allowed_file_types"))

        allowed_mime_types = QuestionWithAnswerReviewerAllowedMimeTypes.from_dict(d.pop("allowed_mime_types"))

        def _parse_max_file_size_mb(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        max_file_size_mb = _parse_max_file_size_mb(d.pop("max_file_size_mb"))

        def _parse_max_files_count(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        max_files_count = _parse_max_files_count(d.pop("max_files_count"))

        def _parse_max_pdf_pages(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        max_pdf_pages = _parse_max_pdf_pages(d.pop("max_pdf_pages"))

        def _parse_min_files_count(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        min_files_count = _parse_min_files_count(d.pop("min_files_count"))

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

        def _parse_likert_scale_length(data: object) -> Union[LikertScaleLengthEnum, None]:
            if data is None:
                return data
            try:
                if not isinstance(data, int):
                    raise TypeError()
                likert_scale_length_type_0 = LikertScaleLengthEnum(data)

                return likert_scale_length_type_0
            except:  # noqa: E722
                pass
            return cast(Union[LikertScaleLengthEnum, None], data)

        likert_scale_length = _parse_likert_scale_length(d.pop("likert_scale_length"))

        likert_low_label = d.pop("likert_low_label")

        likert_high_label = d.pop("likert_high_label")

        likert_allow_na = d.pop("likert_allow_na")

        def _parse_rich_text_char_limit(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        rich_text_char_limit = _parse_rich_text_char_limit(d.pop("rich_text_char_limit"))

        rich_text_toolbar_level = RichTextToolbarLevelEnum(d.pop("rich_text_toolbar_level"))

        export_alias = d.pop("export_alias")

        autofill_source = AutofillSourceEnum(d.pop("autofill_source"))

        def _parse_autofill_value(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        autofill_value = _parse_autofill_value(d.pop("autofill_value"))

        def _parse_prefill(data: object) -> Union["QuestionPrefill", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                prefill_type_1 = QuestionPrefill.from_dict(data)

                return prefill_type_1
            except:  # noqa: E722
                pass
            return cast(Union["QuestionPrefill", None], data)

        prefill = _parse_prefill(d.pop("prefill"))

        hidden_from_applicant = d.pop("hidden_from_applicant")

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

        def _parse_operator(data: object) -> Union[BlankEnum, ChecklistOperators, Unset]:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                operator_type_0 = ChecklistOperators(data)

                return operator_type_0
            except:  # noqa: E722
                pass
            if not isinstance(data, str):
                raise TypeError()
            operator_type_1 = BlankEnum(data)

            return operator_type_1

        operator = _parse_operator(d.pop("operator", UNSET))

        review_answer_value = d.pop("review_answer_value", UNSET)

        always_requires_review = d.pop("always_requires_review", UNSET)

        question_with_answer_reviewer = cls(
            uuid=uuid,
            description=description,
            user_guidance=user_guidance,
            question_type=question_type,
            required=required,
            required_when_question=required_when_question,
            required_when_operator=required_when_operator,
            required_when_value=required_when_value,
            sum_of=sum_of,
            order=order,
            existing_answer=existing_answer,
            question_options=question_options,
            min_items=min_items,
            max_items=max_items,
            column_totals=column_totals,
            unique_columns=unique_columns,
            children=children,
            section=section,
            min_value=min_value,
            max_value=max_value,
            step_value=step_value,
            integer_only=integer_only,
            min_length=min_length,
            max_length=max_length,
            allowed_file_types=allowed_file_types,
            allowed_mime_types=allowed_mime_types,
            max_file_size_mb=max_file_size_mb,
            max_files_count=max_files_count,
            max_pdf_pages=max_pdf_pages,
            min_files_count=min_files_count,
            min_selections=min_selections,
            max_selections=max_selections,
            likert_scale_length=likert_scale_length,
            likert_low_label=likert_low_label,
            likert_high_label=likert_high_label,
            likert_allow_na=likert_allow_na,
            rich_text_char_limit=rich_text_char_limit,
            rich_text_toolbar_level=rich_text_toolbar_level,
            export_alias=export_alias,
            autofill_source=autofill_source,
            autofill_value=autofill_value,
            prefill=prefill,
            hidden_from_applicant=hidden_from_applicant,
            dependencies_info=dependencies_info,
            operator=operator,
            review_answer_value=review_answer_value,
            always_requires_review=always_requires_review,
        )

        question_with_answer_reviewer.additional_properties = d
        return question_with_answer_reviewer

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
