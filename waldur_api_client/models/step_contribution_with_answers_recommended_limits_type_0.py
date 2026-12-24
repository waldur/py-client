from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="StepContributionWithAnswersRecommendedLimitsType0")


@_attrs_define
class StepContributionWithAnswersRecommendedLimitsType0:
    """Per-offering slot of a step collecting recommended amounts: the amounts its offering's team recommends of each
    component the proposal requests, {<component type>: amount}, in the units of the request's limits; recorded on
    submission. Null on any other slot, and for a reader who may not see them: the applicant team reads them only in a
    report released to it.

    """

    additional_properties: dict[str, float] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        step_contribution_with_answers_recommended_limits_type_0 = cls()

        step_contribution_with_answers_recommended_limits_type_0.additional_properties = d
        return step_contribution_with_answers_recommended_limits_type_0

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
