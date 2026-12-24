from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.delivery_problem_enum import DeliveryProblemEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="DeliveryProblem")


@_attrs_define
class DeliveryProblem:
    """
    Attributes:
        problem (Union[Unset, DeliveryProblemEnum]):
        reason (Union[Unset, str]):
    """

    problem: Union[Unset, DeliveryProblemEnum] = UNSET
    reason: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        problem: Union[Unset, str] = UNSET
        if not isinstance(self.problem, Unset):
            problem = self.problem.value

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if problem is not UNSET:
            field_dict["problem"] = problem
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _problem = d.pop("problem", UNSET)
        problem: Union[Unset, DeliveryProblemEnum]
        if isinstance(_problem, Unset):
            problem = UNSET
        else:
            problem = DeliveryProblemEnum(_problem)

        reason = d.pop("reason", UNSET)

        delivery_problem = cls(
            problem=problem,
            reason=reason,
        )

        delivery_problem.additional_properties = d
        return delivery_problem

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
