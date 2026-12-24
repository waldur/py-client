from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.availability_exclusion_reason_enum import AvailabilityExclusionReasonEnum

if TYPE_CHECKING:
    from ..models.availability_site import AvailabilitySite


T = TypeVar("T", bound="AvailabilityComponent")


@_attrs_define
class AvailabilityComponent:
    """
    Attributes:
        name (str):
        role (str):
        on_path (bool):
        value (Union[None, float]): The component's availability, 0..1. Null when unknown or its details are hidden.
        pool_value (Union[None, float]): The component's availability with every site up: what its copies give, without
            the sites' own factors.
        required_count (int):
        sites (list['AvailabilitySite']):
        exclusion_reason (Union[AvailabilityExclusionReasonEnum, None]): Why it does not count toward the service
            figure. Null when it does.
    """

    name: str
    role: str
    on_path: bool
    value: Union[None, float]
    pool_value: Union[None, float]
    required_count: int
    sites: list["AvailabilitySite"]
    exclusion_reason: Union[AvailabilityExclusionReasonEnum, None]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        role = self.role

        on_path = self.on_path

        value: Union[None, float]
        value = self.value

        pool_value: Union[None, float]
        pool_value = self.pool_value

        required_count = self.required_count

        sites = []
        for sites_item_data in self.sites:
            sites_item = sites_item_data.to_dict()
            sites.append(sites_item)

        exclusion_reason: Union[None, str]
        if isinstance(self.exclusion_reason, AvailabilityExclusionReasonEnum):
            exclusion_reason = self.exclusion_reason.value
        else:
            exclusion_reason = self.exclusion_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "role": role,
                "on_path": on_path,
                "value": value,
                "pool_value": pool_value,
                "required_count": required_count,
                "sites": sites,
                "exclusion_reason": exclusion_reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.availability_site import AvailabilitySite

        d = dict(src_dict)
        name = d.pop("name")

        role = d.pop("role")

        on_path = d.pop("on_path")

        def _parse_value(data: object) -> Union[None, float]:
            if data is None:
                return data
            return cast(Union[None, float], data)

        value = _parse_value(d.pop("value"))

        def _parse_pool_value(data: object) -> Union[None, float]:
            if data is None:
                return data
            return cast(Union[None, float], data)

        pool_value = _parse_pool_value(d.pop("pool_value"))

        required_count = d.pop("required_count")

        sites = []
        _sites = d.pop("sites")
        for sites_item_data in _sites:
            sites_item = AvailabilitySite.from_dict(sites_item_data)

            sites.append(sites_item)

        def _parse_exclusion_reason(data: object) -> Union[AvailabilityExclusionReasonEnum, None]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                exclusion_reason_type_0 = AvailabilityExclusionReasonEnum(data)

                return exclusion_reason_type_0
            except:  # noqa: E722
                pass
            return cast(Union[AvailabilityExclusionReasonEnum, None], data)

        exclusion_reason = _parse_exclusion_reason(d.pop("exclusion_reason"))

        availability_component = cls(
            name=name,
            role=role,
            on_path=on_path,
            value=value,
            pool_value=pool_value,
            required_count=required_count,
            sites=sites,
            exclusion_reason=exclusion_reason,
        )

        availability_component.additional_properties = d
        return availability_component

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
