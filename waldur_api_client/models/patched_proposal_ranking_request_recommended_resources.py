from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PatchedProposalRankingRequestRecommendedResources")


@_attrs_define
class PatchedProposalRankingRequestRecommendedResources:
    """Recommended amounts per requested offering and component: {"<requested offering uuid>": {"<component type>":
    amount}}. Left out when a ranking is created, it starts from the amounts the offerings' teams recommended in their
    technical assessments that its author may read. They are then the ranking's, read by whoever reads the round's
    ranking -- the call's panel members and results readers included -- though those may not read the assessments
    themselves. Applicants never read rankings.

    """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        patched_proposal_ranking_request_recommended_resources = cls()

        patched_proposal_ranking_request_recommended_resources.additional_properties = d
        return patched_proposal_ranking_request_recommended_resources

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
