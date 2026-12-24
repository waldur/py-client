from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.release_upgrade_policy_enum import ReleaseUpgradePolicyEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="ResourceReleaseSettings")


@_attrs_define
class ResourceReleaseSettings:
    """
    Attributes:
        enabled (Union[Unset, bool]):
        label (Union[Unset, str]): What the offering calls a release.
        upgrade_policy (Union[Unset, ReleaseUpgradePolicyEnum]):
    """

    enabled: Union[Unset, bool] = UNSET
    label: Union[Unset, str] = UNSET
    upgrade_policy: Union[Unset, ReleaseUpgradePolicyEnum] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        label = self.label

        upgrade_policy: Union[Unset, str] = UNSET
        if not isinstance(self.upgrade_policy, Unset):
            upgrade_policy = self.upgrade_policy.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if label is not UNSET:
            field_dict["label"] = label
        if upgrade_policy is not UNSET:
            field_dict["upgrade_policy"] = upgrade_policy

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        label = d.pop("label", UNSET)

        _upgrade_policy = d.pop("upgrade_policy", UNSET)
        upgrade_policy: Union[Unset, ReleaseUpgradePolicyEnum]
        if isinstance(_upgrade_policy, Unset):
            upgrade_policy = UNSET
        else:
            upgrade_policy = ReleaseUpgradePolicyEnum(_upgrade_policy)

        resource_release_settings = cls(
            enabled=enabled,
            label=label,
            upgrade_policy=upgrade_policy,
        )

        resource_release_settings.additional_properties = d
        return resource_release_settings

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
