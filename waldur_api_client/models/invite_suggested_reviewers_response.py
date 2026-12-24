from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.suggested_reviewer_invitation import SuggestedReviewerInvitation


T = TypeVar("T", bound="InviteSuggestedReviewersResponse")


@_attrs_define
class InviteSuggestedReviewersResponse:
    """
    Attributes:
        invited (int): New pool invitations sent.
        resent (int): Expired invitations sent again.
        linked (int): People linked to the pool entry they already had.
        refused (int): People not invited.
        results (list['SuggestedReviewerInvitation']):
    """

    invited: int
    resent: int
    linked: int
    refused: int
    results: list["SuggestedReviewerInvitation"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invited = self.invited

        resent = self.resent

        linked = self.linked

        refused = self.refused

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "invited": invited,
                "resent": resent,
                "linked": linked,
                "refused": refused,
                "results": results,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.suggested_reviewer_invitation import SuggestedReviewerInvitation

        d = dict(src_dict)
        invited = d.pop("invited")

        resent = d.pop("resent")

        linked = d.pop("linked")

        refused = d.pop("refused")

        results = []
        _results = d.pop("results")
        for results_item_data in _results:
            results_item = SuggestedReviewerInvitation.from_dict(results_item_data)

            results.append(results_item)

        invite_suggested_reviewers_response = cls(
            invited=invited,
            resent=resent,
            linked=linked,
            refused=refused,
            results=results,
        )

        invite_suggested_reviewers_response.additional_properties = d
        return invite_suggested_reviewers_response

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
