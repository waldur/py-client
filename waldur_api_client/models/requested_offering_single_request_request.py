from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RequestedOfferingSingleRequestRequest")


@_attrs_define
class RequestedOfferingSingleRequestRequest:
    """
    Attributes:
        single_request_per_proposal (bool): Whether a proposal may hold at most one request for this offering, and its
            award at most one item on it. Cannot be switched on while a draft proposal holds several requests for the
            offering.
    """

    single_request_per_proposal: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        single_request_per_proposal = self.single_request_per_proposal

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "single_request_per_proposal": single_request_per_proposal,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        single_request_per_proposal = d.pop("single_request_per_proposal")

        requested_offering_single_request_request = cls(
            single_request_per_proposal=single_request_per_proposal,
        )

        requested_offering_single_request_request.additional_properties = d
        return requested_offering_single_request_request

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
