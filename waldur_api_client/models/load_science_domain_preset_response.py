from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.science_domain_preset_conflict import ScienceDomainPresetConflict
    from ..models.science_domain_preset_loaded_domain import ScienceDomainPresetLoadedDomain


T = TypeVar("T", bound="LoadScienceDomainPresetResponse")


@_attrs_define
class LoadScienceDomainPresetResponse:
    """
    Attributes:
        created_domains (int):
        created_subdomains (int):
        skipped_domains (int):
        skipped_subdomains (int):
        already_loaded (list['ScienceDomainPresetLoadedDomain']): Skipped because the portal already had them: the
            domains with the code and the name the preset gives them.
        conflicts (list['ScienceDomainPresetConflict']): Skipped because something else holds the code: a domain, with
            all its sub-domains, when a domain with another name does, and a sub-domain when one under another domain does.
            A sub-domain the same domain has under another name is skipped but not listed.
    """

    created_domains: int
    created_subdomains: int
    skipped_domains: int
    skipped_subdomains: int
    already_loaded: list["ScienceDomainPresetLoadedDomain"]
    conflicts: list["ScienceDomainPresetConflict"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_domains = self.created_domains

        created_subdomains = self.created_subdomains

        skipped_domains = self.skipped_domains

        skipped_subdomains = self.skipped_subdomains

        already_loaded = []
        for already_loaded_item_data in self.already_loaded:
            already_loaded_item = already_loaded_item_data.to_dict()
            already_loaded.append(already_loaded_item)

        conflicts = []
        for conflicts_item_data in self.conflicts:
            conflicts_item = conflicts_item_data.to_dict()
            conflicts.append(conflicts_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_domains": created_domains,
                "created_subdomains": created_subdomains,
                "skipped_domains": skipped_domains,
                "skipped_subdomains": skipped_subdomains,
                "already_loaded": already_loaded,
                "conflicts": conflicts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.science_domain_preset_conflict import ScienceDomainPresetConflict
        from ..models.science_domain_preset_loaded_domain import ScienceDomainPresetLoadedDomain

        d = dict(src_dict)
        created_domains = d.pop("created_domains")

        created_subdomains = d.pop("created_subdomains")

        skipped_domains = d.pop("skipped_domains")

        skipped_subdomains = d.pop("skipped_subdomains")

        already_loaded = []
        _already_loaded = d.pop("already_loaded")
        for already_loaded_item_data in _already_loaded:
            already_loaded_item = ScienceDomainPresetLoadedDomain.from_dict(already_loaded_item_data)

            already_loaded.append(already_loaded_item)

        conflicts = []
        _conflicts = d.pop("conflicts")
        for conflicts_item_data in _conflicts:
            conflicts_item = ScienceDomainPresetConflict.from_dict(conflicts_item_data)

            conflicts.append(conflicts_item)

        load_science_domain_preset_response = cls(
            created_domains=created_domains,
            created_subdomains=created_subdomains,
            skipped_domains=skipped_domains,
            skipped_subdomains=skipped_subdomains,
            already_loaded=already_loaded,
            conflicts=conflicts,
        )

        load_science_domain_preset_response.additional_properties = d
        return load_science_domain_preset_response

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
