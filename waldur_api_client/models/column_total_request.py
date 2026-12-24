from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ColumnTotalRequest")


@_attrs_define
class ColumnTotalRequest:
    """
    Attributes:
        question (str): UUID of a NUMBER question of the repeating group.
        max_ (float): Most the rows may add up to in the column.
        exact (Union[Unset, bool]): The rows must add up to max exactly for the group to count as answered; a draft may
            fall short. Default: False.
    """

    question: str
    max_: float
    exact: Union[Unset, bool] = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        question = self.question

        max_ = self.max_

        exact = self.exact

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "question": question,
                "max": max_,
            }
        )
        if exact is not UNSET:
            field_dict["exact"] = exact

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        question = d.pop("question")

        max_ = d.pop("max")

        exact = d.pop("exact", UNSET)

        column_total_request = cls(
            question=question,
            max_=max_,
            exact=exact,
        )

        column_total_request.additional_properties = d
        return column_total_request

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
