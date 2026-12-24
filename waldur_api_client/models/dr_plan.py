from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dr_gate_operation_enum import DRGateOperationEnum

if TYPE_CHECKING:
    from ..models.dr_plan_finding import DRPlanFinding
    from ..models.dr_plan_row import DRPlanRow
    from ..models.dr_plan_slot import DRPlanSlot


T = TypeVar("T", bound="DRPlan")


@_attrs_define
class DRPlan:
    """
    Attributes:
        operation (DRGateOperationEnum):
        available (bool): Whether the operation can be requested now.
        unavailable_reason (str): Why not, when it cannot.
        rto_seconds (Union[None, int]):
        total_seconds (Union[None, int]): The sum of the steps' known estimates; gates are left out.
        rows (list['DRPlanRow']):
        slots (list['DRPlanSlot']):
        findings (list['DRPlanFinding']):
    """

    operation: DRGateOperationEnum
    available: bool
    unavailable_reason: str
    rto_seconds: Union[None, int]
    total_seconds: Union[None, int]
    rows: list["DRPlanRow"]
    slots: list["DRPlanSlot"]
    findings: list["DRPlanFinding"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        operation = self.operation.value

        available = self.available

        unavailable_reason = self.unavailable_reason

        rto_seconds: Union[None, int]
        rto_seconds = self.rto_seconds

        total_seconds: Union[None, int]
        total_seconds = self.total_seconds

        rows = []
        for rows_item_data in self.rows:
            rows_item = rows_item_data.to_dict()
            rows.append(rows_item)

        slots = []
        for slots_item_data in self.slots:
            slots_item = slots_item_data.to_dict()
            slots.append(slots_item)

        findings = []
        for findings_item_data in self.findings:
            findings_item = findings_item_data.to_dict()
            findings.append(findings_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "operation": operation,
                "available": available,
                "unavailable_reason": unavailable_reason,
                "rto_seconds": rto_seconds,
                "total_seconds": total_seconds,
                "rows": rows,
                "slots": slots,
                "findings": findings,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.dr_plan_finding import DRPlanFinding
        from ..models.dr_plan_row import DRPlanRow
        from ..models.dr_plan_slot import DRPlanSlot

        d = dict(src_dict)
        operation = DRGateOperationEnum(d.pop("operation"))

        available = d.pop("available")

        unavailable_reason = d.pop("unavailable_reason")

        def _parse_rto_seconds(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        rto_seconds = _parse_rto_seconds(d.pop("rto_seconds"))

        def _parse_total_seconds(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        total_seconds = _parse_total_seconds(d.pop("total_seconds"))

        rows = []
        _rows = d.pop("rows")
        for rows_item_data in _rows:
            rows_item = DRPlanRow.from_dict(rows_item_data)

            rows.append(rows_item)

        slots = []
        _slots = d.pop("slots")
        for slots_item_data in _slots:
            slots_item = DRPlanSlot.from_dict(slots_item_data)

            slots.append(slots_item)

        findings = []
        _findings = d.pop("findings")
        for findings_item_data in _findings:
            findings_item = DRPlanFinding.from_dict(findings_item_data)

            findings.append(findings_item)

        dr_plan = cls(
            operation=operation,
            available=available,
            unavailable_reason=unavailable_reason,
            rto_seconds=rto_seconds,
            total_seconds=total_seconds,
            rows=rows,
            slots=slots,
            findings=findings,
        )

        dr_plan.additional_properties = d
        return dr_plan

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
