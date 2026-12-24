from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AnalysisBinding")


@_attrs_define
class AnalysisBinding:
    """
    Attributes:
        uuid (str):
        resource_uuid (str):
        resource_name (str):
        scope_kind (str):
        scope_name (str):
        origin (str):
    """

    uuid: str
    resource_uuid: str
    resource_name: str
    scope_kind: str
    scope_name: str
    origin: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        resource_uuid = self.resource_uuid

        resource_name = self.resource_name

        scope_kind = self.scope_kind

        scope_name = self.scope_name

        origin = self.origin

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "resource_uuid": resource_uuid,
                "resource_name": resource_name,
                "scope_kind": scope_kind,
                "scope_name": scope_name,
                "origin": origin,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid")

        resource_uuid = d.pop("resource_uuid")

        resource_name = d.pop("resource_name")

        scope_kind = d.pop("scope_kind")

        scope_name = d.pop("scope_name")

        origin = d.pop("origin")

        analysis_binding = cls(
            uuid=uuid,
            resource_uuid=resource_uuid,
            resource_name=resource_name,
            scope_kind=scope_kind,
            scope_name=scope_name,
            origin=origin,
        )

        analysis_binding.additional_properties = d
        return analysis_binding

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
