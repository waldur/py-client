from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ProposalScienceField")


@_attrs_define
class ProposalScienceField:
    """
    Attributes:
        sub_domain (UUID):
        share (int): Share of the proposal in this field, in whole percent. The shares of a submitted proposal total
            100.
        sub_domain_name (str):
        sub_domain_code (str): Sub-domain code (e.g. '1.1'). Auto-derived from domain code if left blank.
        domain_uuid (UUID):
        domain_name (str):
        is_primary (bool): The field with the largest share, the first listed on a tie: its sub-domain routes the
            proposal to a panel.
    """

    sub_domain: UUID
    share: int
    sub_domain_name: str
    sub_domain_code: str
    domain_uuid: UUID
    domain_name: str
    is_primary: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sub_domain = str(self.sub_domain)

        share = self.share

        sub_domain_name = self.sub_domain_name

        sub_domain_code = self.sub_domain_code

        domain_uuid = str(self.domain_uuid)

        domain_name = self.domain_name

        is_primary = self.is_primary

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sub_domain": sub_domain,
                "share": share,
                "sub_domain_name": sub_domain_name,
                "sub_domain_code": sub_domain_code,
                "domain_uuid": domain_uuid,
                "domain_name": domain_name,
                "is_primary": is_primary,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        sub_domain = UUID(d.pop("sub_domain"))

        share = d.pop("share")

        sub_domain_name = d.pop("sub_domain_name")

        sub_domain_code = d.pop("sub_domain_code")

        domain_uuid = UUID(d.pop("domain_uuid"))

        domain_name = d.pop("domain_name")

        is_primary = d.pop("is_primary")

        proposal_science_field = cls(
            sub_domain=sub_domain,
            share=share,
            sub_domain_name=sub_domain_name,
            sub_domain_code=sub_domain_code,
            domain_uuid=domain_uuid,
            domain_name=domain_name,
            is_primary=is_primary,
        )

        proposal_science_field.additional_properties = d
        return proposal_science_field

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
