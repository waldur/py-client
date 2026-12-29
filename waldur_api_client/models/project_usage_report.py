from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.project_usage_report_component_units import ProjectUsageReportComponentUnits
    from ..models.project_usage_report_reports import ProjectUsageReportReports
    from ..models.project_usage_report_users import ProjectUsageReportUsers
    from ..models.usage_unit import UsageUnit


T = TypeVar("T", bound="ProjectUsageReport")


@_attrs_define
class ProjectUsageReport:
    """
    Attributes:
        project (str): ProjectIdentifier string e.g. "aiproject.brics"
        reports (ProjectUsageReportReports): "YYYY-MM-DD" → DailyProjectUsageReportJson
        users (ProjectUsageReportUsers): UserIdentifier → local_username. e.g. { "chris.aiproject.brics":
            "chris.aiproject" }
        usage_unit (Union[Unset, UsageUnit]):
        component_units (Union[Unset, ProjectUsageReportComponentUnits]): component_name → its unit. A component that is
            not listed is in usage_unit.
    """

    project: str
    reports: "ProjectUsageReportReports"
    users: "ProjectUsageReportUsers"
    usage_unit: Union[Unset, "UsageUnit"] = UNSET
    component_units: Union[Unset, "ProjectUsageReportComponentUnits"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        project = self.project

        reports = self.reports.to_dict()

        users = self.users.to_dict()

        usage_unit: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.usage_unit, Unset):
            usage_unit = self.usage_unit.to_dict()

        component_units: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.component_units, Unset):
            component_units = self.component_units.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "project": project,
                "reports": reports,
                "users": users,
            }
        )
        if usage_unit is not UNSET:
            field_dict["usage_unit"] = usage_unit
        if component_units is not UNSET:
            field_dict["component_units"] = component_units

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.project_usage_report_component_units import ProjectUsageReportComponentUnits
        from ..models.project_usage_report_reports import ProjectUsageReportReports
        from ..models.project_usage_report_users import ProjectUsageReportUsers
        from ..models.usage_unit import UsageUnit

        d = dict(src_dict)
        project = d.pop("project")

        reports = ProjectUsageReportReports.from_dict(d.pop("reports"))

        users = ProjectUsageReportUsers.from_dict(d.pop("users"))

        _usage_unit = d.pop("usage_unit", UNSET)
        usage_unit: Union[Unset, UsageUnit]
        if isinstance(_usage_unit, Unset):
            usage_unit = UNSET
        else:
            usage_unit = UsageUnit.from_dict(_usage_unit)

        _component_units = d.pop("component_units", UNSET)
        component_units: Union[Unset, ProjectUsageReportComponentUnits]
        if isinstance(_component_units, Unset):
            component_units = UNSET
        else:
            component_units = ProjectUsageReportComponentUnits.from_dict(_component_units)

        project_usage_report = cls(
            project=project,
            reports=reports,
            users=users,
            usage_unit=usage_unit,
            component_units=component_units,
        )

        project_usage_report.additional_properties = d
        return project_usage_report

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
