from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="OfferingLintFinding")


@_attrs_define
class OfferingLintFinding:
    """
    Attributes:
        code (str):
        severity (str): info, warning or error.
        message (str):
        plan_name (str):
        component_type (str):
    """

    code: str
    severity: str
    message: str
    plan_name: str
    component_type: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        severity = self.severity

        message = self.message

        plan_name = self.plan_name

        component_type = self.component_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
                "severity": severity,
                "message": message,
                "plan_name": plan_name,
                "component_type": component_type,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code")

        severity = d.pop("severity")

        message = d.pop("message")

        plan_name = d.pop("plan_name")

        component_type = d.pop("component_type")

        offering_lint_finding = cls(
            code=code,
            severity=severity,
            message=message,
            plan_name=plan_name,
            component_type=component_type,
        )

        offering_lint_finding.additional_properties = d
        return offering_lint_finding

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
