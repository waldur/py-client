from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.unanswered_compliance_question import UnansweredComplianceQuestion


T = TypeVar("T", bound="ProposalCanSubmitResponse")


@_attrs_define
class ProposalCanSubmitResponse:
    """
    Attributes:
        can_submit (Union[Unset, bool]):
        error (Union[None, Unset, str]):
        code (Union[None, Unset, str]): What holds the submission back, for a client to tell the refusals apart:
            'unanswered_compliance_questions', or null where the refusal has no code yet.
        unanswered_questions (Union[None, Unset, list['UnansweredComplianceQuestion']]): With the code
            'unanswered_compliance_questions', the required compliance questions left unanswered, in the form's order. Null
            otherwise, and for a viewer who may not read the proposal's checklist: which questions show depends on the
            answers.
    """

    can_submit: Union[Unset, bool] = UNSET
    error: Union[None, Unset, str] = UNSET
    code: Union[None, Unset, str] = UNSET
    unanswered_questions: Union[None, Unset, list["UnansweredComplianceQuestion"]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        can_submit = self.can_submit

        error: Union[None, Unset, str]
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error

        code: Union[None, Unset, str]
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        unanswered_questions: Union[None, Unset, list[dict[str, Any]]]
        if isinstance(self.unanswered_questions, Unset):
            unanswered_questions = UNSET
        elif isinstance(self.unanswered_questions, list):
            unanswered_questions = []
            for unanswered_questions_type_0_item_data in self.unanswered_questions:
                unanswered_questions_type_0_item = unanswered_questions_type_0_item_data.to_dict()
                unanswered_questions.append(unanswered_questions_type_0_item)

        else:
            unanswered_questions = self.unanswered_questions

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if can_submit is not UNSET:
            field_dict["can_submit"] = can_submit
        if error is not UNSET:
            field_dict["error"] = error
        if code is not UNSET:
            field_dict["code"] = code
        if unanswered_questions is not UNSET:
            field_dict["unanswered_questions"] = unanswered_questions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.unanswered_compliance_question import UnansweredComplianceQuestion

        d = dict(src_dict)
        can_submit = d.pop("can_submit", UNSET)

        def _parse_error(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        error = _parse_error(d.pop("error", UNSET))

        def _parse_code(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        code = _parse_code(d.pop("code", UNSET))

        def _parse_unanswered_questions(data: object) -> Union[None, Unset, list["UnansweredComplianceQuestion"]]:
            if data is None:
                return data
            if isinstance(data, Unset):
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
            return cast(Union[None, Unset, list["UnansweredComplianceQuestion"]], data)

        unanswered_questions = _parse_unanswered_questions(d.pop("unanswered_questions", UNSET))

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
