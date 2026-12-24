from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PatchedProposalReviewRequestCriteriaScores")


@_attrs_define
class PatchedProposalReviewRequestCriteriaScores:
    """Score per criterion, on score_scale, keyed by criterion UUID. Writing it replaces the scores, and summary_score
    becomes their weighted average, rounded half up to the nearest score of the scale, or their weighted sum on a call
    that sums them.

    """

    additional_properties: dict[str, Union[None, float]] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        patched_proposal_review_request_criteria_scores = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():

            def _parse_additional_property(data: object) -> Union[None, float]:
                if data is None:
                    return data
                return cast(Union[None, float], data)

            additional_property = _parse_additional_property(prop_dict)

            additional_properties[prop_name] = additional_property

        patched_proposal_review_request_criteria_scores.additional_properties = additional_properties
        return patched_proposal_review_request_criteria_scores

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Union[None, float]:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Union[None, float]) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
