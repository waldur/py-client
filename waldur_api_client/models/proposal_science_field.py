from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProposalScienceField")


@_attrs_define
class ProposalScienceField:
    """
    Attributes:
        sub_domain (Union[Unset, UUID]):
        share (Union[Unset, int]): Share of the proposal in this field, in whole percent. The shares of a submitted
            proposal total 100.
        sub_domain_name (Union[Unset, str]):
        sub_domain_code (Union[Unset, str]): Sub-domain code (e.g. '1.1'). Auto-derived from domain code if left blank.
        domain_uuid (Union[Unset, UUID]):
        domain_name (Union[Unset, str]):
        is_primary (Union[Unset, bool]): The field with the largest share, the first listed on a tie: its sub-domain
            routes the proposal to a panel.
    """

    sub_domain: Union[Unset, UUID] = UNSET
    share: Union[Unset, int] = UNSET
    sub_domain_name: Union[Unset, str] = UNSET
    sub_domain_code: Union[Unset, str] = UNSET
    domain_uuid: Union[Unset, UUID] = UNSET
    domain_name: Union[Unset, str] = UNSET
    is_primary: Union[Unset, bool] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sub_domain: Union[Unset, str] = UNSET
        if not isinstance(self.sub_domain, Unset):
            sub_domain = str(self.sub_domain)

        share = self.share

        sub_domain_name = self.sub_domain_name

        sub_domain_code = self.sub_domain_code

        domain_uuid: Union[Unset, str] = UNSET
        if not isinstance(self.domain_uuid, Unset):
            domain_uuid = str(self.domain_uuid)

        domain_name = self.domain_name

        is_primary = self.is_primary

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if sub_domain is not UNSET:
            field_dict["sub_domain"] = sub_domain
        if share is not UNSET:
            field_dict["share"] = share
        if sub_domain_name is not UNSET:
            field_dict["sub_domain_name"] = sub_domain_name
        if sub_domain_code is not UNSET:
            field_dict["sub_domain_code"] = sub_domain_code
        if domain_uuid is not UNSET:
            field_dict["domain_uuid"] = domain_uuid
        if domain_name is not UNSET:
            field_dict["domain_name"] = domain_name
        if is_primary is not UNSET:
            field_dict["is_primary"] = is_primary

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _sub_domain = d.pop("sub_domain", UNSET)
        sub_domain: Union[Unset, UUID]
        if isinstance(_sub_domain, Unset):
            sub_domain = UNSET
        else:
            sub_domain = UUID(_sub_domain)

        share = d.pop("share", UNSET)

        sub_domain_name = d.pop("sub_domain_name", UNSET)

        sub_domain_code = d.pop("sub_domain_code", UNSET)

        _domain_uuid = d.pop("domain_uuid", UNSET)
        domain_uuid: Union[Unset, UUID]
        if isinstance(_domain_uuid, Unset):
            domain_uuid = UNSET
        else:
            domain_uuid = UUID(_domain_uuid)

        domain_name = d.pop("domain_name", UNSET)

        is_primary = d.pop("is_primary", UNSET)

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
