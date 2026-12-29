from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.usage_unit import UsageUnit


T = TypeVar("T", bound="ProjectUsageReportComponentUnits")


@_attrs_define
class ProjectUsageReportComponentUnits:
    """component_name → its unit. A component that is not listed is in usage_unit."""

    additional_properties: dict[str, "UsageUnit"] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.usage_unit import UsageUnit

        d = dict(src_dict)
        project_usage_report_component_units = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = UsageUnit.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        project_usage_report_component_units.additional_properties = additional_properties
        return project_usage_report_component_units

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> "UsageUnit":
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: "UsageUnit") -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
