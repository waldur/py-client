from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.autofill_source_enum import AutofillSourceEnum
from ..models.blank_enum import BlankEnum
from ..models.checklist_operators import ChecklistOperators
from ..models.dependency_logic_operator_enum import DependencyLogicOperatorEnum
from ..models.likert_scale_length_enum import LikertScaleLengthEnum
from ..models.question_type_enum import QuestionTypeEnum
from ..models.rich_text_toolbar_level_enum import RichTextToolbarLevelEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.column_total import ColumnTotal
    from ..models.question_admin_guidance_answer_value_type_0 import QuestionAdminGuidanceAnswerValueType0
    from ..models.question_options_admin import QuestionOptionsAdmin


T = TypeVar("T", bound="QuestionAdmin")


@_attrs_define
class QuestionAdmin:
    """
    Attributes:
        uuid (UUID):
        question_options (list['QuestionOptionsAdmin']):
        url (str):
        checklist_name (str):
        checklist_uuid (UUID):
        checklist_type (str):
        checklist (str):
        has_answers (bool): Whether the question, or the repeating group holding it, has answers. Its answer type,
            limits and conditions then stay as they are, unless staff change them.
        required (Union[Unset, bool]):
        required_when_question (Union[None, UUID, Unset]): Question whose answer makes this one required, while it meets
            required_when_operator and required_when_value. Null when no answer does. The question is shown either way.
        required_when_operator (Union[BlankEnum, ChecklistOperators, Unset]): Operator comparing the answer to
            required_when_question with required_when_value.
        required_when_value (Union[Unset, Any]): Answer value(s) to required_when_question that make this question
            required. Not used by the not_empty operator.
        sum_of (Union[Unset, list[UUID]]): Questions of the same checklist whose answers this NUMBER question adds up:
            NUMBER, RATING, or SINGLE_SELECT questions whose options are all numbers. Its answer is worked out whenever one
            of them is saved, and cannot be given directly. Empty for a question answered as usual.
        prefill_from (Union[None, UUID, Unset]): Question of an earlier step's form whose answer this question starts
            from while it has none. The step must be among the inputs of the step this question is asked at.
        description (Union[Unset, str]):
        user_guidance (Union[Unset, str]): Additional guidance text visible to users when answering and reviewing
        question_type (Union[Unset, QuestionTypeEnum]):
        order (Union[Unset, int]):
        parent (Union[None, UUID, Unset]): Repeating group the question belongs to; its answers are kept per row in the
            group's answer.
        section (Union[None, UUID, Unset]): SECTION type question the question is shown under. Hiding the section hides
            it.
        min_items (Union[None, Unset, int]): Fewest rows a REPEATING_GROUP answer may have. A required group needs at
            least one row either way.
        max_items (Union[None, Unset, int]): Most rows a REPEATING_GROUP answer may have.
        column_totals (Union[Unset, list['ColumnTotal']]): Limits on the sum of a number column of a REPEATING_GROUP.
        unique_columns (Union[Unset, list[str]]): UUIDs of questions of a REPEATING_GROUP whose answers must differ from
            row to row.
        min_value (Union[None, Unset, str]): Minimum value allowed for NUMBER, YEAR, and RATING type questions
        max_value (Union[None, Unset, str]): Maximum value allowed for NUMBER, YEAR, and RATING type questions
        step_value (Union[None, Unset, str]): Step between the answers a NUMBER or RATING question takes: an answer less
            min_value (0 without one) is a whole number of steps. 0.5 takes half points.
        integer_only (Union[Unset, bool]): Accept only whole numbers as answers to a NUMBER question.
        min_length (Union[None, Unset, int]): Fewest characters an answer to a TEXT_INPUT or TEXT_AREA question may
            have. A blank answer is no answer, so it is not held to it.
        max_length (Union[None, Unset, int]): Most characters an answer to a TEXT_INPUT or TEXT_AREA question may have.
        allowed_file_types (Union[Unset, list[str]]):
        allowed_mime_types (Union[Unset, list[str]]):
        max_file_size_mb (Union[None, Unset, int]): Maximum file size in megabytes. If not set, no size limit is
            enforced.
        max_files_count (Union[None, Unset, int]): Maximum number of files allowed for MULTIPLE_FILES type questions. If
            not set, no count limit is enforced.
        max_pdf_pages (Union[None, Unset, int]): Most pages a PDF uploaded to a FILE or MULTIPLE_FILES question may
            have. Only for questions that accept PDF files alone.
        min_files_count (Union[None, Unset, int]): Fewest files a required MULTIPLE_FILES question needs to count as
            answered. Fewer may be saved while the form is a draft.
        min_selections (Union[None, Unset, int]): Fewest options a required MULTI_SELECT question needs to count as
            answered. Fewer may be saved while the form is a draft.
        max_selections (Union[None, Unset, int]): Most options a MULTI_SELECT answer may choose.
        likert_scale_length (Union[LikertScaleLengthEnum, None, Unset]): Number of points on the Likert scale (3, 5, or
            7). Required for LIKERT type questions.
        likert_low_label (Union[Unset, str]): Label for the lowest point on the Likert scale (e.g. 'Strongly disagree').
            Optional.
        likert_high_label (Union[Unset, str]): Label for the highest point on the Likert scale (e.g. 'Strongly agree').
            Optional.
        likert_allow_na (Union[Unset, bool]): Allow respondents to choose 'N/A' as an answer for LIKERT type questions.
        rich_text_char_limit (Union[None, Unset, int]): Maximum number of characters allowed in RICH_TEXT type answers.
            If not set, no limit is enforced.
        rich_text_toolbar_level (Union[BlankEnum, RichTextToolbarLevelEnum, Unset]): Toolbar level for the rich text
            editor: 'minimal', 'standard', or 'extended'.
        export_alias (Union[Unset, str]): Column header of the question's answers in exports, in place of its text.
            Unique within the checklist.
        autofill_source (Union[AutofillSourceEnum, BlankEnum, Unset]): Profile field of the user filling in the form
            that is suggested as the answer while the question has none.
        hidden_from_applicant (Union[Unset, bool]): Keep the question's answers from the applicant team, such as a
            confidential note to the call team in an evaluation form. On a section it applies to every question in it.
        operator (Union[BlankEnum, ChecklistOperators, Unset]):
        review_answer_value (Union[Unset, Any]):
        always_requires_review (Union[Unset, bool]): This question always requires review regardless of answer
        guidance_answer_value (Union['QuestionAdminGuidanceAnswerValueType0', None, Unset]): Answer value that triggers
            display of user guidance.
        guidance_operator (Union[BlankEnum, ChecklistOperators, Unset]): Operator to use when comparing answer with
            guidance_answer_value
        always_show_guidance (Union[Unset, bool]): Show user guidance always, regardless of answer. If False, guidance
            is conditional on answer matching guidance_answer_value with guidance_operator
        dependency_logic_operator (Union[Unset, DependencyLogicOperatorEnum]):
    """

    uuid: UUID
    question_options: list["QuestionOptionsAdmin"]
    url: str
    checklist_name: str
    checklist_uuid: UUID
    checklist_type: str
    checklist: str
    has_answers: bool
    required: Union[Unset, bool] = UNSET
    required_when_question: Union[None, UUID, Unset] = UNSET
    required_when_operator: Union[BlankEnum, ChecklistOperators, Unset] = UNSET
    required_when_value: Union[Unset, Any] = UNSET
    sum_of: Union[Unset, list[UUID]] = UNSET
    prefill_from: Union[None, UUID, Unset] = UNSET
    description: Union[Unset, str] = UNSET
    user_guidance: Union[Unset, str] = UNSET
    question_type: Union[Unset, QuestionTypeEnum] = UNSET
    order: Union[Unset, int] = UNSET
    parent: Union[None, UUID, Unset] = UNSET
    section: Union[None, UUID, Unset] = UNSET
    min_items: Union[None, Unset, int] = UNSET
    max_items: Union[None, Unset, int] = UNSET
    column_totals: Union[Unset, list["ColumnTotal"]] = UNSET
    unique_columns: Union[Unset, list[str]] = UNSET
    min_value: Union[None, Unset, str] = UNSET
    max_value: Union[None, Unset, str] = UNSET
    step_value: Union[None, Unset, str] = UNSET
    integer_only: Union[Unset, bool] = UNSET
    min_length: Union[None, Unset, int] = UNSET
    max_length: Union[None, Unset, int] = UNSET
    allowed_file_types: Union[Unset, list[str]] = UNSET
    allowed_mime_types: Union[Unset, list[str]] = UNSET
    max_file_size_mb: Union[None, Unset, int] = UNSET
    max_files_count: Union[None, Unset, int] = UNSET
    max_pdf_pages: Union[None, Unset, int] = UNSET
    min_files_count: Union[None, Unset, int] = UNSET
    min_selections: Union[None, Unset, int] = UNSET
    max_selections: Union[None, Unset, int] = UNSET
    likert_scale_length: Union[LikertScaleLengthEnum, None, Unset] = UNSET
    likert_low_label: Union[Unset, str] = UNSET
    likert_high_label: Union[Unset, str] = UNSET
    likert_allow_na: Union[Unset, bool] = UNSET
    rich_text_char_limit: Union[None, Unset, int] = UNSET
    rich_text_toolbar_level: Union[BlankEnum, RichTextToolbarLevelEnum, Unset] = UNSET
    export_alias: Union[Unset, str] = UNSET
    autofill_source: Union[AutofillSourceEnum, BlankEnum, Unset] = UNSET
    hidden_from_applicant: Union[Unset, bool] = UNSET
    operator: Union[BlankEnum, ChecklistOperators, Unset] = UNSET
    review_answer_value: Union[Unset, Any] = UNSET
    always_requires_review: Union[Unset, bool] = UNSET
    guidance_answer_value: Union["QuestionAdminGuidanceAnswerValueType0", None, Unset] = UNSET
    guidance_operator: Union[BlankEnum, ChecklistOperators, Unset] = UNSET
    always_show_guidance: Union[Unset, bool] = UNSET
    dependency_logic_operator: Union[Unset, DependencyLogicOperatorEnum] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.question_admin_guidance_answer_value_type_0 import QuestionAdminGuidanceAnswerValueType0

        uuid = str(self.uuid)

        question_options = []
        for question_options_item_data in self.question_options:
            question_options_item = question_options_item_data.to_dict()
            question_options.append(question_options_item)

        url = self.url

        checklist_name = self.checklist_name

        checklist_uuid = str(self.checklist_uuid)

        checklist_type = self.checklist_type

        checklist = self.checklist

        has_answers = self.has_answers

        required = self.required

        required_when_question: Union[None, Unset, str]
        if isinstance(self.required_when_question, Unset):
            required_when_question = UNSET
        elif isinstance(self.required_when_question, UUID):
            required_when_question = str(self.required_when_question)
        else:
            required_when_question = self.required_when_question

        required_when_operator: Union[Unset, str]
        if isinstance(self.required_when_operator, Unset):
            required_when_operator = UNSET
        elif isinstance(self.required_when_operator, ChecklistOperators):
            required_when_operator = self.required_when_operator.value
        else:
            required_when_operator = self.required_when_operator.value

        required_when_value = self.required_when_value

        sum_of: Union[Unset, list[str]] = UNSET
        if not isinstance(self.sum_of, Unset):
            sum_of = []
            for sum_of_item_data in self.sum_of:
                sum_of_item = str(sum_of_item_data)
                sum_of.append(sum_of_item)

        prefill_from: Union[None, Unset, str]
        if isinstance(self.prefill_from, Unset):
            prefill_from = UNSET
        elif isinstance(self.prefill_from, UUID):
            prefill_from = str(self.prefill_from)
        else:
            prefill_from = self.prefill_from

        description = self.description

        user_guidance = self.user_guidance

        question_type: Union[Unset, str] = UNSET
        if not isinstance(self.question_type, Unset):
            question_type = self.question_type.value

        order = self.order

        parent: Union[None, Unset, str]
        if isinstance(self.parent, Unset):
            parent = UNSET
        elif isinstance(self.parent, UUID):
            parent = str(self.parent)
        else:
            parent = self.parent

        section: Union[None, Unset, str]
        if isinstance(self.section, Unset):
            section = UNSET
        elif isinstance(self.section, UUID):
            section = str(self.section)
        else:
            section = self.section

        min_items: Union[None, Unset, int]
        if isinstance(self.min_items, Unset):
            min_items = UNSET
        else:
            min_items = self.min_items

        max_items: Union[None, Unset, int]
        if isinstance(self.max_items, Unset):
            max_items = UNSET
        else:
            max_items = self.max_items

        column_totals: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.column_totals, Unset):
            column_totals = []
            for column_totals_item_data in self.column_totals:
                column_totals_item = column_totals_item_data.to_dict()
                column_totals.append(column_totals_item)

        unique_columns: Union[Unset, list[str]] = UNSET
        if not isinstance(self.unique_columns, Unset):
            unique_columns = self.unique_columns

        min_value: Union[None, Unset, str]
        if isinstance(self.min_value, Unset):
            min_value = UNSET
        else:
            min_value = self.min_value

        max_value: Union[None, Unset, str]
        if isinstance(self.max_value, Unset):
            max_value = UNSET
        else:
            max_value = self.max_value

        step_value: Union[None, Unset, str]
        if isinstance(self.step_value, Unset):
            step_value = UNSET
        else:
            step_value = self.step_value

        integer_only = self.integer_only

        min_length: Union[None, Unset, int]
        if isinstance(self.min_length, Unset):
            min_length = UNSET
        else:
            min_length = self.min_length

        max_length: Union[None, Unset, int]
        if isinstance(self.max_length, Unset):
            max_length = UNSET
        else:
            max_length = self.max_length

        allowed_file_types: Union[Unset, list[str]] = UNSET
        if not isinstance(self.allowed_file_types, Unset):
            allowed_file_types = self.allowed_file_types

        allowed_mime_types: Union[Unset, list[str]] = UNSET
        if not isinstance(self.allowed_mime_types, Unset):
            allowed_mime_types = self.allowed_mime_types

        max_file_size_mb: Union[None, Unset, int]
        if isinstance(self.max_file_size_mb, Unset):
            max_file_size_mb = UNSET
        else:
            max_file_size_mb = self.max_file_size_mb

        max_files_count: Union[None, Unset, int]
        if isinstance(self.max_files_count, Unset):
            max_files_count = UNSET
        else:
            max_files_count = self.max_files_count

        max_pdf_pages: Union[None, Unset, int]
        if isinstance(self.max_pdf_pages, Unset):
            max_pdf_pages = UNSET
        else:
            max_pdf_pages = self.max_pdf_pages

        min_files_count: Union[None, Unset, int]
        if isinstance(self.min_files_count, Unset):
            min_files_count = UNSET
        else:
            min_files_count = self.min_files_count

        min_selections: Union[None, Unset, int]
        if isinstance(self.min_selections, Unset):
            min_selections = UNSET
        else:
            min_selections = self.min_selections

        max_selections: Union[None, Unset, int]
        if isinstance(self.max_selections, Unset):
            max_selections = UNSET
        else:
            max_selections = self.max_selections

        likert_scale_length: Union[None, Unset, int]
        if isinstance(self.likert_scale_length, Unset):
            likert_scale_length = UNSET
        elif isinstance(self.likert_scale_length, LikertScaleLengthEnum):
            likert_scale_length = self.likert_scale_length.value
        else:
            likert_scale_length = self.likert_scale_length

        likert_low_label = self.likert_low_label

        likert_high_label = self.likert_high_label

        likert_allow_na = self.likert_allow_na

        rich_text_char_limit: Union[None, Unset, int]
        if isinstance(self.rich_text_char_limit, Unset):
            rich_text_char_limit = UNSET
        else:
            rich_text_char_limit = self.rich_text_char_limit

        rich_text_toolbar_level: Union[Unset, str]
        if isinstance(self.rich_text_toolbar_level, Unset):
            rich_text_toolbar_level = UNSET
        elif isinstance(self.rich_text_toolbar_level, RichTextToolbarLevelEnum):
            rich_text_toolbar_level = self.rich_text_toolbar_level.value
        else:
            rich_text_toolbar_level = self.rich_text_toolbar_level.value

        export_alias = self.export_alias

        autofill_source: Union[Unset, str]
        if isinstance(self.autofill_source, Unset):
            autofill_source = UNSET
        elif isinstance(self.autofill_source, AutofillSourceEnum):
            autofill_source = self.autofill_source.value
        else:
            autofill_source = self.autofill_source.value

        hidden_from_applicant = self.hidden_from_applicant

        operator: Union[Unset, str]
        if isinstance(self.operator, Unset):
            operator = UNSET
        elif isinstance(self.operator, ChecklistOperators):
            operator = self.operator.value
        else:
            operator = self.operator.value

        review_answer_value = self.review_answer_value

        always_requires_review = self.always_requires_review

        guidance_answer_value: Union[None, Unset, dict[str, Any]]
        if isinstance(self.guidance_answer_value, Unset):
            guidance_answer_value = UNSET
        elif isinstance(self.guidance_answer_value, QuestionAdminGuidanceAnswerValueType0):
            guidance_answer_value = self.guidance_answer_value.to_dict()
        else:
            guidance_answer_value = self.guidance_answer_value

        guidance_operator: Union[Unset, str]
        if isinstance(self.guidance_operator, Unset):
            guidance_operator = UNSET
        elif isinstance(self.guidance_operator, ChecklistOperators):
            guidance_operator = self.guidance_operator.value
        else:
            guidance_operator = self.guidance_operator.value

        always_show_guidance = self.always_show_guidance

        dependency_logic_operator: Union[Unset, str] = UNSET
        if not isinstance(self.dependency_logic_operator, Unset):
            dependency_logic_operator = self.dependency_logic_operator.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "question_options": question_options,
                "url": url,
                "checklist_name": checklist_name,
                "checklist_uuid": checklist_uuid,
                "checklist_type": checklist_type,
                "checklist": checklist,
                "has_answers": has_answers,
            }
        )
        if required is not UNSET:
            field_dict["required"] = required
        if required_when_question is not UNSET:
            field_dict["required_when_question"] = required_when_question
        if required_when_operator is not UNSET:
            field_dict["required_when_operator"] = required_when_operator
        if required_when_value is not UNSET:
            field_dict["required_when_value"] = required_when_value
        if sum_of is not UNSET:
            field_dict["sum_of"] = sum_of
        if prefill_from is not UNSET:
            field_dict["prefill_from"] = prefill_from
        if description is not UNSET:
            field_dict["description"] = description
        if user_guidance is not UNSET:
            field_dict["user_guidance"] = user_guidance
        if question_type is not UNSET:
            field_dict["question_type"] = question_type
        if order is not UNSET:
            field_dict["order"] = order
        if parent is not UNSET:
            field_dict["parent"] = parent
        if section is not UNSET:
            field_dict["section"] = section
        if min_items is not UNSET:
            field_dict["min_items"] = min_items
        if max_items is not UNSET:
            field_dict["max_items"] = max_items
        if column_totals is not UNSET:
            field_dict["column_totals"] = column_totals
        if unique_columns is not UNSET:
            field_dict["unique_columns"] = unique_columns
        if min_value is not UNSET:
            field_dict["min_value"] = min_value
        if max_value is not UNSET:
            field_dict["max_value"] = max_value
        if step_value is not UNSET:
            field_dict["step_value"] = step_value
        if integer_only is not UNSET:
            field_dict["integer_only"] = integer_only
        if min_length is not UNSET:
            field_dict["min_length"] = min_length
        if max_length is not UNSET:
            field_dict["max_length"] = max_length
        if allowed_file_types is not UNSET:
            field_dict["allowed_file_types"] = allowed_file_types
        if allowed_mime_types is not UNSET:
            field_dict["allowed_mime_types"] = allowed_mime_types
        if max_file_size_mb is not UNSET:
            field_dict["max_file_size_mb"] = max_file_size_mb
        if max_files_count is not UNSET:
            field_dict["max_files_count"] = max_files_count
        if max_pdf_pages is not UNSET:
            field_dict["max_pdf_pages"] = max_pdf_pages
        if min_files_count is not UNSET:
            field_dict["min_files_count"] = min_files_count
        if min_selections is not UNSET:
            field_dict["min_selections"] = min_selections
        if max_selections is not UNSET:
            field_dict["max_selections"] = max_selections
        if likert_scale_length is not UNSET:
            field_dict["likert_scale_length"] = likert_scale_length
        if likert_low_label is not UNSET:
            field_dict["likert_low_label"] = likert_low_label
        if likert_high_label is not UNSET:
            field_dict["likert_high_label"] = likert_high_label
        if likert_allow_na is not UNSET:
            field_dict["likert_allow_na"] = likert_allow_na
        if rich_text_char_limit is not UNSET:
            field_dict["rich_text_char_limit"] = rich_text_char_limit
        if rich_text_toolbar_level is not UNSET:
            field_dict["rich_text_toolbar_level"] = rich_text_toolbar_level
        if export_alias is not UNSET:
            field_dict["export_alias"] = export_alias
        if autofill_source is not UNSET:
            field_dict["autofill_source"] = autofill_source
        if hidden_from_applicant is not UNSET:
            field_dict["hidden_from_applicant"] = hidden_from_applicant
        if operator is not UNSET:
            field_dict["operator"] = operator
        if review_answer_value is not UNSET:
            field_dict["review_answer_value"] = review_answer_value
        if always_requires_review is not UNSET:
            field_dict["always_requires_review"] = always_requires_review
        if guidance_answer_value is not UNSET:
            field_dict["guidance_answer_value"] = guidance_answer_value
        if guidance_operator is not UNSET:
            field_dict["guidance_operator"] = guidance_operator
        if always_show_guidance is not UNSET:
            field_dict["always_show_guidance"] = always_show_guidance
        if dependency_logic_operator is not UNSET:
            field_dict["dependency_logic_operator"] = dependency_logic_operator

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.column_total import ColumnTotal
        from ..models.question_admin_guidance_answer_value_type_0 import QuestionAdminGuidanceAnswerValueType0
        from ..models.question_options_admin import QuestionOptionsAdmin

        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        question_options = []
        _question_options = d.pop("question_options")
        for question_options_item_data in _question_options:
            question_options_item = QuestionOptionsAdmin.from_dict(question_options_item_data)

            question_options.append(question_options_item)

        url = d.pop("url")

        checklist_name = d.pop("checklist_name")

        checklist_uuid = UUID(d.pop("checklist_uuid"))

        checklist_type = d.pop("checklist_type")

        checklist = d.pop("checklist")

        has_answers = d.pop("has_answers")

        required = d.pop("required", UNSET)

        def _parse_required_when_question(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                required_when_question_type_0 = UUID(data)

                return required_when_question_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        required_when_question = _parse_required_when_question(d.pop("required_when_question", UNSET))

        def _parse_required_when_operator(data: object) -> Union[BlankEnum, ChecklistOperators, Unset]:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                required_when_operator_type_0 = ChecklistOperators(data)

                return required_when_operator_type_0
            except:  # noqa: E722
                pass
            if not isinstance(data, str):
                raise TypeError()
            required_when_operator_type_1 = BlankEnum(data)

            return required_when_operator_type_1

        required_when_operator = _parse_required_when_operator(d.pop("required_when_operator", UNSET))

        required_when_value = d.pop("required_when_value", UNSET)

        sum_of = []
        _sum_of = d.pop("sum_of", UNSET)
        for sum_of_item_data in _sum_of or []:
            sum_of_item = UUID(sum_of_item_data)

            sum_of.append(sum_of_item)

        def _parse_prefill_from(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                prefill_from_type_0 = UUID(data)

                return prefill_from_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        prefill_from = _parse_prefill_from(d.pop("prefill_from", UNSET))

        description = d.pop("description", UNSET)

        user_guidance = d.pop("user_guidance", UNSET)

        _question_type = d.pop("question_type", UNSET)
        question_type: Union[Unset, QuestionTypeEnum]
        if isinstance(_question_type, Unset):
            question_type = UNSET
        else:
            question_type = QuestionTypeEnum(_question_type)

        order = d.pop("order", UNSET)

        def _parse_parent(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                parent_type_0 = UUID(data)

                return parent_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        parent = _parse_parent(d.pop("parent", UNSET))

        def _parse_section(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                section_type_0 = UUID(data)

                return section_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        section = _parse_section(d.pop("section", UNSET))

        def _parse_min_items(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        min_items = _parse_min_items(d.pop("min_items", UNSET))

        def _parse_max_items(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        max_items = _parse_max_items(d.pop("max_items", UNSET))

        column_totals = []
        _column_totals = d.pop("column_totals", UNSET)
        for column_totals_item_data in _column_totals or []:
            column_totals_item = ColumnTotal.from_dict(column_totals_item_data)

            column_totals.append(column_totals_item)

        unique_columns = cast(list[str], d.pop("unique_columns", UNSET))

        def _parse_min_value(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        min_value = _parse_min_value(d.pop("min_value", UNSET))

        def _parse_max_value(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        max_value = _parse_max_value(d.pop("max_value", UNSET))

        def _parse_step_value(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        step_value = _parse_step_value(d.pop("step_value", UNSET))

        integer_only = d.pop("integer_only", UNSET)

        def _parse_min_length(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        min_length = _parse_min_length(d.pop("min_length", UNSET))

        def _parse_max_length(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        max_length = _parse_max_length(d.pop("max_length", UNSET))

        allowed_file_types = cast(list[str], d.pop("allowed_file_types", UNSET))

        allowed_mime_types = cast(list[str], d.pop("allowed_mime_types", UNSET))

        def _parse_max_file_size_mb(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        max_file_size_mb = _parse_max_file_size_mb(d.pop("max_file_size_mb", UNSET))

        def _parse_max_files_count(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        max_files_count = _parse_max_files_count(d.pop("max_files_count", UNSET))

        def _parse_max_pdf_pages(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        max_pdf_pages = _parse_max_pdf_pages(d.pop("max_pdf_pages", UNSET))

        def _parse_min_files_count(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        min_files_count = _parse_min_files_count(d.pop("min_files_count", UNSET))

        def _parse_min_selections(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        min_selections = _parse_min_selections(d.pop("min_selections", UNSET))

        def _parse_max_selections(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        max_selections = _parse_max_selections(d.pop("max_selections", UNSET))

        def _parse_likert_scale_length(data: object) -> Union[LikertScaleLengthEnum, None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, int):
                    raise TypeError()
                likert_scale_length_type_0 = LikertScaleLengthEnum(data)

                return likert_scale_length_type_0
            except:  # noqa: E722
                pass
            return cast(Union[LikertScaleLengthEnum, None, Unset], data)

        likert_scale_length = _parse_likert_scale_length(d.pop("likert_scale_length", UNSET))

        likert_low_label = d.pop("likert_low_label", UNSET)

        likert_high_label = d.pop("likert_high_label", UNSET)

        likert_allow_na = d.pop("likert_allow_na", UNSET)

        def _parse_rich_text_char_limit(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        rich_text_char_limit = _parse_rich_text_char_limit(d.pop("rich_text_char_limit", UNSET))

        def _parse_rich_text_toolbar_level(data: object) -> Union[BlankEnum, RichTextToolbarLevelEnum, Unset]:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                rich_text_toolbar_level_type_0 = RichTextToolbarLevelEnum(data)

                return rich_text_toolbar_level_type_0
            except:  # noqa: E722
                pass
            if not isinstance(data, str):
                raise TypeError()
            rich_text_toolbar_level_type_1 = BlankEnum(data)

            return rich_text_toolbar_level_type_1

        rich_text_toolbar_level = _parse_rich_text_toolbar_level(d.pop("rich_text_toolbar_level", UNSET))

        export_alias = d.pop("export_alias", UNSET)

        def _parse_autofill_source(data: object) -> Union[AutofillSourceEnum, BlankEnum, Unset]:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                autofill_source_type_0 = AutofillSourceEnum(data)

                return autofill_source_type_0
            except:  # noqa: E722
                pass
            if not isinstance(data, str):
                raise TypeError()
            autofill_source_type_1 = BlankEnum(data)

            return autofill_source_type_1

        autofill_source = _parse_autofill_source(d.pop("autofill_source", UNSET))

        hidden_from_applicant = d.pop("hidden_from_applicant", UNSET)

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

        def _parse_guidance_answer_value(data: object) -> Union["QuestionAdminGuidanceAnswerValueType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                guidance_answer_value_type_0 = QuestionAdminGuidanceAnswerValueType0.from_dict(data)

                return guidance_answer_value_type_0
            except:  # noqa: E722
                pass
            return cast(Union["QuestionAdminGuidanceAnswerValueType0", None, Unset], data)

        guidance_answer_value = _parse_guidance_answer_value(d.pop("guidance_answer_value", UNSET))

        def _parse_guidance_operator(data: object) -> Union[BlankEnum, ChecklistOperators, Unset]:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                guidance_operator_type_0 = ChecklistOperators(data)

                return guidance_operator_type_0
            except:  # noqa: E722
                pass
            if not isinstance(data, str):
                raise TypeError()
            guidance_operator_type_1 = BlankEnum(data)

            return guidance_operator_type_1

        guidance_operator = _parse_guidance_operator(d.pop("guidance_operator", UNSET))

        always_show_guidance = d.pop("always_show_guidance", UNSET)

        _dependency_logic_operator = d.pop("dependency_logic_operator", UNSET)
        dependency_logic_operator: Union[Unset, DependencyLogicOperatorEnum]
        if isinstance(_dependency_logic_operator, Unset):
            dependency_logic_operator = UNSET
        else:
            dependency_logic_operator = DependencyLogicOperatorEnum(_dependency_logic_operator)

        question_admin = cls(
            uuid=uuid,
            question_options=question_options,
            url=url,
            checklist_name=checklist_name,
            checklist_uuid=checklist_uuid,
            checklist_type=checklist_type,
            checklist=checklist,
            has_answers=has_answers,
            required=required,
            required_when_question=required_when_question,
            required_when_operator=required_when_operator,
            required_when_value=required_when_value,
            sum_of=sum_of,
            prefill_from=prefill_from,
            description=description,
            user_guidance=user_guidance,
            question_type=question_type,
            order=order,
            parent=parent,
            section=section,
            min_items=min_items,
            max_items=max_items,
            column_totals=column_totals,
            unique_columns=unique_columns,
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
            hidden_from_applicant=hidden_from_applicant,
            operator=operator,
            review_answer_value=review_answer_value,
            always_requires_review=always_requires_review,
            guidance_answer_value=guidance_answer_value,
            guidance_operator=guidance_operator,
            always_show_guidance=always_show_guidance,
            dependency_logic_operator=dependency_logic_operator,
        )

        question_admin.additional_properties = d
        return question_admin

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
