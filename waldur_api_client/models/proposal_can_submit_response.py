from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.unanswered_compliance_question import UnansweredComplianceQuestion


T = TypeVar("T", bound="ProposalCanSubmitResponse")


@_attrs_define
class ProposalCanSubmitResponse:
    """
    Attributes:
        can_submit (bool):
        error (Union[None, str]):
        code (Union[None, str]): What holds the submission back, for a client to tell the refusals apart:
            'unanswered_compliance_questions', or null where the refusal has no code yet.
        unanswered_questions (Union[None, list['UnansweredComplianceQuestion']]): With the code
            'unanswered_compliance_questions', the required compliance questions left unanswered, in the form's order. Null
            otherwise, and for a viewer who may not read the proposal's checklist: which questions show depends on the
            answers.
    """

    can_submit: bool
    error: Union[None, str]
    code: Union[None, str]
    unanswered_questions: Union[None, list["UnansweredComplianceQuestion"]]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        can_submit = self.can_submit

        error: Union[None, str]
        error = self.error

        code: Union[None, str]
        code = self.code

        unanswered_questions: Union[None, list[dict[str, Any]]]
        if isinstance(self.unanswered_questions, list):
            unanswered_questions = []
            for unanswered_questions_type_0_item_data in self.unanswered_questions:
                unanswered_questions_type_0_item = unanswered_questions_type_0_item_data.to_dict()
                unanswered_questions.append(unanswered_questions_type_0_item)

        else:
            unanswered_questions = self.unanswered_questions

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "can_submit": can_submit,
                "error": error,
                "code": code,
                "unanswered_questions": unanswered_questions,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.unanswered_compliance_question import UnansweredComplianceQuestion

        d = dict(src_dict)
        can_submit = d.pop("can_submit")

        def _parse_error(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        error = _parse_error(d.pop("error"))

        def _parse_code(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        code = _parse_code(d.pop("code"))

        def _parse_unanswered_questions(data: object) -> Union[None, list["UnansweredComplianceQuestion"]]:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                unanswered_questions_type_0 = []
                _unanswered_questions_type_0 = data
                for unanswered_questions_type_0_item_data in _unanswered_questions_type_0:
                    unanswered_questions_type_0_item = UnansweredComplianceQuestion.from_dict(
                        unanswered_questions_type_0_item_data
                    )

                    unanswered_questions_type_0.append(unanswered_questions_type_0_item)

                return unanswered_questions_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, list["UnansweredComplianceQuestion"]], data)

        unanswered_questions = _parse_unanswered_questions(d.pop("unanswered_questions"))

        proposal_can_submit_response = cls(
            can_submit=can_submit,
            error=error,
            code=code,
            unanswered_questions=unanswered_questions,
        )

        proposal_can_submit_response.additional_properties = d
        return proposal_can_submit_response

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
