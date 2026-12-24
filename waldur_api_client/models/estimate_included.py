from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EstimateIncluded")


@_attrs_define
class EstimateIncluded:
    """
    Attributes:
        component_uuid (str):
        component_name (str):
        owner_component_uuid (Union[None, str]): Null, as are the other owner fields, when the reference is broken or
            the caller may not see the owner's infosystem.
        owner_component_name (Union[None, str]):
        owner_environment_uuid (Union[None, str]):
        owner_environment_name (Union[None, str]):
        broken (bool): The referenced component was deleted.
    """

    component_uuid: str
    component_name: str
    owner_component_uuid: Union[None, str]
    owner_component_name: Union[None, str]
    owner_environment_uuid: Union[None, str]
    owner_environment_name: Union[None, str]
    broken: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        component_uuid = self.component_uuid

        component_name = self.component_name

        owner_component_uuid: Union[None, str]
        owner_component_uuid = self.owner_component_uuid

        owner_component_name: Union[None, str]
        owner_component_name = self.owner_component_name

        owner_environment_uuid: Union[None, str]
        owner_environment_uuid = self.owner_environment_uuid

        owner_environment_name: Union[None, str]
        owner_environment_name = self.owner_environment_name

        broken = self.broken

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "component_uuid": component_uuid,
                "component_name": component_name,
                "owner_component_uuid": owner_component_uuid,
                "owner_component_name": owner_component_name,
                "owner_environment_uuid": owner_environment_uuid,
                "owner_environment_name": owner_environment_name,
                "broken": broken,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        component_uuid = d.pop("component_uuid")

        component_name = d.pop("component_name")

        def _parse_owner_component_uuid(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        owner_component_uuid = _parse_owner_component_uuid(d.pop("owner_component_uuid"))

        def _parse_owner_component_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        owner_component_name = _parse_owner_component_name(d.pop("owner_component_name"))

        def _parse_owner_environment_uuid(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        owner_environment_uuid = _parse_owner_environment_uuid(d.pop("owner_environment_uuid"))

        def _parse_owner_environment_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        owner_environment_name = _parse_owner_environment_name(d.pop("owner_environment_name"))

        broken = d.pop("broken")

        estimate_included = cls(
            component_uuid=component_uuid,
            component_name=component_name,
            owner_component_uuid=owner_component_uuid,
            owner_component_name=owner_component_name,
            owner_environment_uuid=owner_environment_uuid,
            owner_environment_name=owner_environment_name,
            broken=broken,
        )

        estimate_included.additional_properties = d
        return estimate_included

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
