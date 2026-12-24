from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AnalysisReferenced")


@_attrs_define
class AnalysisReferenced:
    """
    Attributes:
        component_uuid (str):
        component_name (str):
        environment_uuid (str):
        environment_name (str):
    """

    component_uuid: str
    component_name: str
    environment_uuid: str
    environment_name: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        component_uuid = self.component_uuid

        component_name = self.component_name

        environment_uuid = self.environment_uuid

        environment_name = self.environment_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "component_uuid": component_uuid,
                "component_name": component_name,
                "environment_uuid": environment_uuid,
                "environment_name": environment_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        component_uuid = d.pop("component_uuid")

        component_name = d.pop("component_name")

        environment_uuid = d.pop("environment_uuid")

        environment_name = d.pop("environment_name")

        analysis_referenced = cls(
            component_uuid=component_uuid,
            component_name=component_name,
            environment_uuid=environment_uuid,
            environment_name=environment_name,
        )

        analysis_referenced.additional_properties = d
        return analysis_referenced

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
