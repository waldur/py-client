from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="K8SSiteFlavor")


@_attrs_define
class K8SSiteFlavor:
    """
    Attributes:
        offering_uuid (str): UUID of the site's OpenStack tenant offering.
        flavor_uuid (str): UUID of the flavor on that site.
    """

    offering_uuid: str
    flavor_uuid: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        offering_uuid = self.offering_uuid

        flavor_uuid = self.flavor_uuid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "offering_uuid": offering_uuid,
                "flavor_uuid": flavor_uuid,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        offering_uuid = d.pop("offering_uuid")

        flavor_uuid = d.pop("flavor_uuid")

        k8s_site_flavor = cls(
            offering_uuid=offering_uuid,
            flavor_uuid=flavor_uuid,
        )

        k8s_site_flavor.additional_properties = d
        return k8s_site_flavor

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
