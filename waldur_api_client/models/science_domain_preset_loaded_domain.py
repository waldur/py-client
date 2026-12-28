from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ScienceDomainPresetLoadedDomain")


@_attrs_define
class ScienceDomainPresetLoadedDomain:
    """
    Attributes:
        code (str):
        name (str):
        loaded_subdomains_count (int): Number of the preset's sub-domains the domain already had, matched by code
            whatever their names.
    """

    code: str
    name: str
    loaded_subdomains_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        name = self.name

        loaded_subdomains_count = self.loaded_subdomains_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
                "name": name,
                "loaded_subdomains_count": loaded_subdomains_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code")

        name = d.pop("name")

        loaded_subdomains_count = d.pop("loaded_subdomains_count")

        science_domain_preset_loaded_domain = cls(
            code=code,
            name=name,
            loaded_subdomains_count=loaded_subdomains_count,
        )

        science_domain_preset_loaded_domain.additional_properties = d
        return science_domain_preset_loaded_domain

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
