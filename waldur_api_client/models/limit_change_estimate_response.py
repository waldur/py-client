import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

if TYPE_CHECKING:
    from ..models.limit_change_estimate_line import LimitChangeEstimateLine


T = TypeVar("T", bound="LimitChangeEstimateResponse")


@_attrs_define
class LimitChangeEstimateResponse:
    """
    Attributes:
        lines (list['LimitChangeEstimateLine']):
        remaining_months (int): The months left of the term, a partial month counted as a whole one. Kept for older
            clients: the change is priced on remaining_months_exact.
        remaining_months_exact (str): The calendar months left of the term, a partial month as the fraction of its own
            days, which the change is priced for.
        remaining_days (int): The days left of the term.
        end_date (Union[None, datetime.date]):
        new_end_date (Union[None, datetime.date]): The end date after the change: later than end_date when the offering
            moves the end date out for a lowered limit instead of crediting it.
        discount_total (str):
        total (str): What the limit change is charged now, less known discounts; negative for a credit.
    """

    lines: list["LimitChangeEstimateLine"]
    remaining_months: int
    remaining_months_exact: str
    remaining_days: int
    end_date: Union[None, datetime.date]
    new_end_date: Union[None, datetime.date]
    discount_total: str
    total: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        lines = []
        for lines_item_data in self.lines:
            lines_item = lines_item_data.to_dict()
            lines.append(lines_item)

        remaining_months = self.remaining_months

        remaining_months_exact = self.remaining_months_exact

        remaining_days = self.remaining_days

        end_date: Union[None, str]
        if isinstance(self.end_date, datetime.date):
            end_date = self.end_date.isoformat()
        else:
            end_date = self.end_date

        new_end_date: Union[None, str]
        if isinstance(self.new_end_date, datetime.date):
            new_end_date = self.new_end_date.isoformat()
        else:
            new_end_date = self.new_end_date

        discount_total = self.discount_total

        total = self.total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "lines": lines,
                "remaining_months": remaining_months,
                "remaining_months_exact": remaining_months_exact,
                "remaining_days": remaining_days,
                "end_date": end_date,
                "new_end_date": new_end_date,
                "discount_total": discount_total,
                "total": total,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.limit_change_estimate_line import LimitChangeEstimateLine

        d = dict(src_dict)
        lines = []
        _lines = d.pop("lines")
        for lines_item_data in _lines:
            lines_item = LimitChangeEstimateLine.from_dict(lines_item_data)

            lines.append(lines_item)

        remaining_months = d.pop("remaining_months")

        remaining_months_exact = d.pop("remaining_months_exact")

        remaining_days = d.pop("remaining_days")

        def _parse_end_date(data: object) -> Union[None, datetime.date]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = isoparse(data).date()

                return end_date_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.date], data)

        end_date = _parse_end_date(d.pop("end_date"))

        def _parse_new_end_date(data: object) -> Union[None, datetime.date]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                new_end_date_type_0 = isoparse(data).date()

                return new_end_date_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.date], data)

        new_end_date = _parse_new_end_date(d.pop("new_end_date"))

        discount_total = d.pop("discount_total")

        total = d.pop("total")

        limit_change_estimate_response = cls(
            lines=lines,
            remaining_months=remaining_months,
            remaining_months_exact=remaining_months_exact,
            remaining_days=remaining_days,
            end_date=end_date,
            new_end_date=new_end_date,
            discount_total=discount_total,
            total=total,
        )

        limit_change_estimate_response.additional_properties = d
        return limit_change_estimate_response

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
