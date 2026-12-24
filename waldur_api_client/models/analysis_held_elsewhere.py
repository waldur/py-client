from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AnalysisHeldElsewhere")


@_attrs_define
class AnalysisHeldElsewhere:
    """
    Attributes:
        resource_uuid (str):
        resource_name (str):
        component_name (Union[None, str]):
        environment_name (Union[None, str]):
    """

    resource_uuid: str
    resource_name: str
    component_name: Union[None, str]
    environment_name: Union[None, str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        resource_uuid = self.resource_uuid

        resource_name = self.resource_name

        component_name: Union[None, str]
        component_name = self.component_name

        environment_name: Union[None, str]
        environment_name = self.environment_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "resource_uuid": resource_uuid,
                "resource_name": resource_name,
                "component_name": component_name,
                "environment_name": environment_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        resource_uuid = d.pop("resource_uuid")

        resource_name = d.pop("resource_name")

        def _parse_component_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        component_name = _parse_component_name(d.pop("component_name"))

        def _parse_environment_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        environment_name = _parse_environment_name(d.pop("environment_name"))

        analysis_held_elsewhere = cls(
            resource_uuid=resource_uuid,
            resource_name=resource_name,
            component_name=component_name,
            environment_name=environment_name,
        )

        analysis_held_elsewhere.additional_properties = d
        return analysis_held_elsewhere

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
