from collections.abc import Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dr_plan_finding_code_enum import DRPlanFindingCodeEnum
from ..models.role_hygiene_finding_severity_enum import RoleHygieneFindingSeverityEnum

T = TypeVar("T", bound="DRPlanFinding")


@_attrs_define
class DRPlanFinding:
    """
    Attributes:
        code (DRPlanFindingCodeEnum):
        severity (RoleHygieneFindingSeverityEnum):
        message (str):
        gate (Union[None, str]): The uuid of the gate it is about, if any.
    """

    code: DRPlanFindingCodeEnum
    severity: RoleHygieneFindingSeverityEnum
    message: str
    gate: Union[None, str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code.value

        severity = self.severity.value

        message = self.message

        gate: Union[None, str]
        gate = self.gate

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
                "severity": severity,
                "message": message,
                "gate": gate,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = DRPlanFindingCodeEnum(d.pop("code"))

        severity = RoleHygieneFindingSeverityEnum(d.pop("severity"))

        message = d.pop("message")

        def _parse_gate(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        gate = _parse_gate(d.pop("gate"))

        dr_plan_finding = cls(
            code=code,
            severity=severity,
            message=message,
            gate=gate,
        )

        dr_plan_finding.additional_properties = d
        return dr_plan_finding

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
