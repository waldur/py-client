from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="NestedSoftwareCatalogRequest")


@_attrs_define
class NestedSoftwareCatalogRequest:
    """
    Attributes:
        enabled_cpu_family (Union[Unset, list[str]]): List of enabled CPU families: ['x86_64', 'aarch64']
        enabled_cpu_microarchitectures (Union[Unset, list[str]]): List of enabled CPU microarchitectures: ['generic',
            'zen3']
        tracks_installation (Union[Unset, bool]): Whether the offering records which versions of this catalog are
            installed. When disabled, every version counts as available.
    """

    enabled_cpu_family: Union[Unset, list[str]] = UNSET
    enabled_cpu_microarchitectures: Union[Unset, list[str]] = UNSET
    tracks_installation: Union[Unset, bool] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled_cpu_family: Union[Unset, list[str]] = UNSET
        if not isinstance(self.enabled_cpu_family, Unset):
            enabled_cpu_family = self.enabled_cpu_family

        enabled_cpu_microarchitectures: Union[Unset, list[str]] = UNSET
        if not isinstance(self.enabled_cpu_microarchitectures, Unset):
            enabled_cpu_microarchitectures = self.enabled_cpu_microarchitectures

        tracks_installation = self.tracks_installation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if enabled_cpu_family is not UNSET:
            field_dict["enabled_cpu_family"] = enabled_cpu_family
        if enabled_cpu_microarchitectures is not UNSET:
            field_dict["enabled_cpu_microarchitectures"] = enabled_cpu_microarchitectures
        if tracks_installation is not UNSET:
            field_dict["tracks_installation"] = tracks_installation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled_cpu_family = cast(list[str], d.pop("enabled_cpu_family", UNSET))

        enabled_cpu_microarchitectures = cast(list[str], d.pop("enabled_cpu_microarchitectures", UNSET))

        tracks_installation = d.pop("tracks_installation", UNSET)

        nested_software_catalog_request = cls(
            enabled_cpu_family=enabled_cpu_family,
            enabled_cpu_microarchitectures=enabled_cpu_microarchitectures,
            tracks_installation=tracks_installation,
        )

        nested_software_catalog_request.additional_properties = d
        return nested_software_catalog_request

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
