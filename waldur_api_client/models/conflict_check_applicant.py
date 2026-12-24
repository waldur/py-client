from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.conflict_check_applicant_affiliations_type_0 import ConflictCheckApplicantAffiliationsType0


T = TypeVar("T", bound="ConflictCheckApplicant")


@_attrs_define
class ConflictCheckApplicant:
    """
    Attributes:
        full_name (Union[None, Unset, str]):
        organization (Union[None, Unset, str]):
        affiliations (Union['ConflictCheckApplicantAffiliationsType0', None, Unset]):
    """

    full_name: Union[None, Unset, str] = UNSET
    organization: Union[None, Unset, str] = UNSET
    affiliations: Union["ConflictCheckApplicantAffiliationsType0", None, Unset] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.conflict_check_applicant_affiliations_type_0 import ConflictCheckApplicantAffiliationsType0

        full_name: Union[None, Unset, str]
        if isinstance(self.full_name, Unset):
            full_name = UNSET
        else:
            full_name = self.full_name

        organization: Union[None, Unset, str]
        if isinstance(self.organization, Unset):
            organization = UNSET
        else:
            organization = self.organization

        affiliations: Union[None, Unset, dict[str, Any]]
        if isinstance(self.affiliations, Unset):
            affiliations = UNSET
        elif isinstance(self.affiliations, ConflictCheckApplicantAffiliationsType0):
            affiliations = self.affiliations.to_dict()
        else:
            affiliations = self.affiliations

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if full_name is not UNSET:
            field_dict["full_name"] = full_name
        if organization is not UNSET:
            field_dict["organization"] = organization
        if affiliations is not UNSET:
            field_dict["affiliations"] = affiliations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.conflict_check_applicant_affiliations_type_0 import ConflictCheckApplicantAffiliationsType0

        d = dict(src_dict)

        def _parse_full_name(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        full_name = _parse_full_name(d.pop("full_name", UNSET))

        def _parse_organization(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        organization = _parse_organization(d.pop("organization", UNSET))

        def _parse_affiliations(data: object) -> Union["ConflictCheckApplicantAffiliationsType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                affiliations_type_0 = ConflictCheckApplicantAffiliationsType0.from_dict(data)

                return affiliations_type_0
            except:  # noqa: E722
                pass
            return cast(Union["ConflictCheckApplicantAffiliationsType0", None, Unset], data)

        affiliations = _parse_affiliations(d.pop("affiliations", UNSET))

        conflict_check_applicant = cls(
            full_name=full_name,
            organization=organization,
            affiliations=affiliations,
        )

        conflict_check_applicant.additional_properties = d
        return conflict_check_applicant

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
