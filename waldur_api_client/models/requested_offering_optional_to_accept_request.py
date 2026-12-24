from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RequestedOfferingOptionalToAcceptRequest")


@_attrs_define
class RequestedOfferingOptionalToAcceptRequest:
    """
    Attributes:
        optional_to_accept (bool): Whether an applicant may decline what is awarded on this offering while accepting the
            rest of the award, in the award response. A declined item is not provisioned.
    """

    optional_to_accept: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        optional_to_accept = self.optional_to_accept

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "optional_to_accept": optional_to_accept,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        optional_to_accept = d.pop("optional_to_accept")

        requested_offering_optional_to_accept_request = cls(
            optional_to_accept=optional_to_accept,
        )

        requested_offering_optional_to_accept_request.additional_properties = d
        return requested_offering_optional_to_accept_request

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
