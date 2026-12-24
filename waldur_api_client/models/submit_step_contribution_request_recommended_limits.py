from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SubmitStepContributionRequestRecommendedLimits")


@_attrs_define
class SubmitStepContributionRequestRecommendedLimits:
    """On a step collecting recommended amounts, a per-offering slot's recommended amount of each component the proposal
    requests of the offering, {<component type>: amount}, in the units of the request's limits. Optional; fixed once
    submitted.

    """

    additional_properties: dict[str, float] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        submit_step_contribution_request_recommended_limits = cls()

        submit_step_contribution_request_recommended_limits.additional_properties = d
        return submit_step_contribution_request_recommended_limits

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> float:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: float) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
