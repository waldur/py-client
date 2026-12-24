from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.coi_severity_level import COISeverityLevel
from ..models.coi_type_enum import CoiTypeEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="ReportConflictRequest")


@_attrs_define
class ReportConflictRequest:
    """
    Attributes:
        coi_type (CoiTypeEnum):
        description (str): What the conflict is, for the call's managers.
        severity (Union[Unset, COISeverityLevel]):
    """

    coi_type: CoiTypeEnum
    description: str
    severity: Union[Unset, COISeverityLevel] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        coi_type = self.coi_type.value

        description = self.description

        severity: Union[Unset, str] = UNSET
        if not isinstance(self.severity, Unset):
            severity = self.severity.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "coi_type": coi_type,
                "description": description,
            }
        )
        if severity is not UNSET:
            field_dict["severity"] = severity

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        coi_type = CoiTypeEnum(d.pop("coi_type"))

        description = d.pop("description")

        _severity = d.pop("severity", UNSET)
        severity: Union[Unset, COISeverityLevel]
        if isinstance(_severity, Unset):
            severity = UNSET
        else:
            severity = COISeverityLevel(_severity)

        report_conflict_request = cls(
            coi_type=coi_type,
            description=description,
            severity=severity,
        )

        report_conflict_request.additional_properties = d
        return report_conflict_request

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
