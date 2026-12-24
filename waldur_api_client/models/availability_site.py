from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.availability_resource import AvailabilityResource


T = TypeVar("T", bound="AvailabilitySite")


@_attrs_define
class AvailabilitySite:
    """
    Attributes:
        site (str):
        site_value (Union[None, float]): The site's own availability, 0..1: the promise of the offering that defines it,
            the parent of a per-tenant offering or else the resources' own offering. Null when unknown.
        resources (list['AvailabilityResource']):
        pool_value (Union[None, float]): The probability that enough of the copies in the site are up: 1 − Π(1 − a), or
            k-of-n when more than one copy is required.
        value (Union[None, float]): site_value × pool_value.
    """

    site: str
    site_value: Union[None, float]
    resources: list["AvailabilityResource"]
    pool_value: Union[None, float]
    value: Union[None, float]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        site = self.site

        site_value: Union[None, float]
        site_value = self.site_value

        resources = []
        for resources_item_data in self.resources:
            resources_item = resources_item_data.to_dict()
            resources.append(resources_item)

        pool_value: Union[None, float]
        pool_value = self.pool_value

        value: Union[None, float]
        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "site": site,
                "site_value": site_value,
                "resources": resources,
                "pool_value": pool_value,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.availability_resource import AvailabilityResource

        d = dict(src_dict)
        site = d.pop("site")

        def _parse_site_value(data: object) -> Union[None, float]:
            if data is None:
                return data
            return cast(Union[None, float], data)

        site_value = _parse_site_value(d.pop("site_value"))

        resources = []
        _resources = d.pop("resources")
        for resources_item_data in _resources:
            resources_item = AvailabilityResource.from_dict(resources_item_data)

            resources.append(resources_item)

        def _parse_pool_value(data: object) -> Union[None, float]:
            if data is None:
                return data
            return cast(Union[None, float], data)

        pool_value = _parse_pool_value(d.pop("pool_value"))

        def _parse_value(data: object) -> Union[None, float]:
            if data is None:
                return data
            return cast(Union[None, float], data)

        value = _parse_value(d.pop("value"))

        availability_site = cls(
            site=site,
            site_value=site_value,
            resources=resources,
            pool_value=pool_value,
            value=value,
        )

        availability_site.additional_properties = d
        return availability_site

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
