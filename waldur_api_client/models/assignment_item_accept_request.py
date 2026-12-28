from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AssignmentItemAcceptRequest")


@_attrs_define
class AssignmentItemAcceptRequest:
    """
    Attributes:
        coi_confirmed (Union[Unset, bool]): The reviewer confirms having no conflict of interest with the proposal, in
            the words of the item's coi_declaration_text. Required where the item's coi_confirmation_required says so.
            Default: False.
    """

    coi_confirmed: Union[Unset, bool] = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        coi_confirmed = self.coi_confirmed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if coi_confirmed is not UNSET:
            field_dict["coi_confirmed"] = coi_confirmed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        coi_confirmed = d.pop("coi_confirmed", UNSET)

        assignment_item_accept_request = cls(
            coi_confirmed=coi_confirmed,
        )

        assignment_item_accept_request.additional_properties = d
        return assignment_item_accept_request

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
