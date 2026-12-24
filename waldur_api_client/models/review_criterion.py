from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReviewCriterion")


@_attrs_define
class ReviewCriterion:
    """
    Attributes:
        uuid (Union[Unset, str]): Key of the criterion in criteria_scores.
        name (Union[Unset, str]):
        order (Union[Unset, int]):
        weight (Union[Unset, int]): Weight in the overall score, relative to the step's other criteria.
    """

    uuid: Union[Unset, str] = UNSET
    name: Union[Unset, str] = UNSET
    order: Union[Unset, int] = UNSET
    weight: Union[Unset, int] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        order = self.order

        weight = self.weight

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if name is not UNSET:
            field_dict["name"] = name
        if order is not UNSET:
            field_dict["order"] = order
        if weight is not UNSET:
            field_dict["weight"] = weight

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid", UNSET)

        name = d.pop("name", UNSET)

        order = d.pop("order", UNSET)

        weight = d.pop("weight", UNSET)

        review_criterion = cls(
            uuid=uuid,
            name=name,
            order=order,
            weight=weight,
        )

        review_criterion.additional_properties = d
        return review_criterion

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
