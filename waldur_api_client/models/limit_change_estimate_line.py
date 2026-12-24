import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

T = TypeVar("T", bound="LimitChangeEstimateLine")


@_attrs_define
class LimitChangeEstimateLine:
    """
    Attributes:
        component_type (str):
        component_name (str):
        current_limit (float):
        new_limit (float):
        unit_price (str): The plan's price per unit per month.
        measured_unit (str):
        period_start (datetime.date):
        period_end (datetime.date):
        months (int): The months left of the term, a partial month counted as a whole one. Kept for older clients: the
            line is priced on months_exact.
        months_exact (str): The calendar months left of the term, which the line is priced for: whole months counted
            back from the end date, and the days left over as the fraction of the month they fall in.
        days (int): The days left of the term.
        quantity (str): The units charged: the limit difference x months_exact; negative for a credit.
        total (str): The line's price before any volume discount; negative for a credit.
        discount_percent (str):
        discount_total (str): The volume discount on this line, with the line's sign.
        discount_deferred (bool): A volume discount may apply on the invoice that cannot be priced now, because it is
            aggregated over the organization's resources.
    """

    component_type: str
    component_name: str
    current_limit: float
    new_limit: float
    unit_price: str
    measured_unit: str
    period_start: datetime.date
    period_end: datetime.date
    months: int
    months_exact: str
    days: int
    quantity: str
    total: str
    discount_percent: str
    discount_total: str
    discount_deferred: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        component_type = self.component_type

        component_name = self.component_name

        current_limit = self.current_limit

        new_limit = self.new_limit

        unit_price = self.unit_price

        measured_unit = self.measured_unit

        period_start = self.period_start.isoformat()

        period_end = self.period_end.isoformat()

        months = self.months

        months_exact = self.months_exact

        days = self.days

        quantity = self.quantity

        total = self.total

        discount_percent = self.discount_percent

        discount_total = self.discount_total

        discount_deferred = self.discount_deferred

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "component_type": component_type,
                "component_name": component_name,
                "current_limit": current_limit,
                "new_limit": new_limit,
                "unit_price": unit_price,
                "measured_unit": measured_unit,
                "period_start": period_start,
                "period_end": period_end,
                "months": months,
                "months_exact": months_exact,
                "days": days,
                "quantity": quantity,
                "total": total,
                "discount_percent": discount_percent,
                "discount_total": discount_total,
                "discount_deferred": discount_deferred,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        component_type = d.pop("component_type")

        component_name = d.pop("component_name")

        current_limit = d.pop("current_limit")

        new_limit = d.pop("new_limit")

        unit_price = d.pop("unit_price")

        measured_unit = d.pop("measured_unit")

        period_start = isoparse(d.pop("period_start")).date()

        period_end = isoparse(d.pop("period_end")).date()

        months = d.pop("months")

        months_exact = d.pop("months_exact")

        days = d.pop("days")

        quantity = d.pop("quantity")

        total = d.pop("total")

        discount_percent = d.pop("discount_percent")

        discount_total = d.pop("discount_total")

        discount_deferred = d.pop("discount_deferred")

        limit_change_estimate_line = cls(
            component_type=component_type,
            component_name=component_name,
            current_limit=current_limit,
            new_limit=new_limit,
            unit_price=unit_price,
            measured_unit=measured_unit,
            period_start=period_start,
            period_end=period_end,
            months=months,
            months_exact=months_exact,
            days=days,
            quantity=quantity,
            total=total,
            discount_percent=discount_percent,
            discount_total=discount_total,
            discount_deferred=discount_deferred,
        )

        limit_change_estimate_line.additional_properties = d
        return limit_change_estimate_line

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
