from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.contribution_question_comment_request import ContributionQuestionCommentRequest


T = TypeVar("T", bound="ReturnContributionRequest")


@_attrs_define
class ReturnContributionRequest:
    """
    Attributes:
        contribution_uuid (UUID): The submitted contribution to return.
        comment (str): What is to change, for its author. Never shown to the applicant.
        question_comments (Union[Unset, list['ContributionQuestionCommentRequest']]): Comments on single questions of
            the step's form.
    """

    contribution_uuid: UUID
    comment: str
    question_comments: Union[Unset, list["ContributionQuestionCommentRequest"]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        contribution_uuid = str(self.contribution_uuid)

        comment = self.comment

        question_comments: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.question_comments, Unset):
            question_comments = []
            for question_comments_item_data in self.question_comments:
                question_comments_item = question_comments_item_data.to_dict()
                question_comments.append(question_comments_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "contribution_uuid": contribution_uuid,
                "comment": comment,
            }
        )
        if question_comments is not UNSET:
            field_dict["question_comments"] = question_comments

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.contribution_question_comment_request import ContributionQuestionCommentRequest

        d = dict(src_dict)
        contribution_uuid = UUID(d.pop("contribution_uuid"))

        comment = d.pop("comment")

        question_comments = []
        _question_comments = d.pop("question_comments", UNSET)
        for question_comments_item_data in _question_comments or []:
            question_comments_item = ContributionQuestionCommentRequest.from_dict(question_comments_item_data)

            question_comments.append(question_comments_item)

        return_contribution_request = cls(
            contribution_uuid=contribution_uuid,
            comment=comment,
            question_comments=question_comments,
        )

        return_contribution_request.additional_properties = d
        return return_contribution_request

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
