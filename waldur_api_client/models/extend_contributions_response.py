from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.extended_contribution import ExtendedContribution


T = TypeVar("T", bound="ExtendContributionsResponse")


@_attrs_define
class ExtendContributionsResponse:
    """
    Attributes:
        extended_count (int):
        refused_count (int):
        results (list['ExtendedContribution']): One per contribution, in the order named.
    """

    extended_count: int
    refused_count: int
    results: list["ExtendedContribution"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        extended_count = self.extended_count

        refused_count = self.refused_count

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "extended_count": extended_count,
                "refused_count": refused_count,
                "results": results,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.extended_contribution import ExtendedContribution

        d = dict(src_dict)
        extended_count = d.pop("extended_count")

        refused_count = d.pop("refused_count")

        results = []
        _results = d.pop("results")
        for results_item_data in _results:
            results_item = ExtendedContribution.from_dict(results_item_data)

            results.append(results_item)

        extend_contributions_response = cls(
            extended_count=extended_count,
            refused_count=refused_count,
            results=results,
        )

        extend_contributions_response.additional_properties = d
        return extend_contributions_response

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
