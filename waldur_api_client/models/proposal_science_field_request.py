from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ProposalScienceFieldRequest")


@_attrs_define
class ProposalScienceFieldRequest:
    """
    Attributes:
        sub_domain (UUID):
        share (int): Share of the proposal in this field, in whole percent. The shares of a submitted proposal total
            100.
    """

    sub_domain: UUID
    share: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sub_domain = str(self.sub_domain)

        share = self.share

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sub_domain": sub_domain,
                "share": share,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        sub_domain = UUID(d.pop("sub_domain"))

        share = d.pop("share")

        proposal_science_field_request = cls(
            sub_domain=sub_domain,
            share=share,
        )

        proposal_science_field_request.additional_properties = d
        return proposal_science_field_request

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
