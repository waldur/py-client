import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

T = TypeVar("T", bound="PendingScheduleChange")


@_attrs_define
class PendingScheduleChange:
    """
    Attributes:
        current_due_at (Union[None, datetime.datetime]):
        planned_due_at (Union[None, datetime.datetime]):
        count (int): Proposals at the step affected.
    """

    current_due_at: Union[None, datetime.datetime]
    planned_due_at: Union[None, datetime.datetime]
    count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        current_due_at: Union[None, str]
        if isinstance(self.current_due_at, datetime.datetime):
            current_due_at = self.current_due_at.isoformat()
        else:
            current_due_at = self.current_due_at

        planned_due_at: Union[None, str]
        if isinstance(self.planned_due_at, datetime.datetime):
            planned_due_at = self.planned_due_at.isoformat()
        else:
            planned_due_at = self.planned_due_at

        count = self.count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "current_due_at": current_due_at,
                "planned_due_at": planned_due_at,
                "count": count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_current_due_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                current_due_at_type_0 = isoparse(data)

                return current_due_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        current_due_at = _parse_current_due_at(d.pop("current_due_at"))

        def _parse_planned_due_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                planned_due_at_type_0 = isoparse(data)

                return planned_due_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        planned_due_at = _parse_planned_due_at(d.pop("planned_due_at"))

        count = d.pop("count")

        pending_schedule_change = cls(
            current_due_at=current_due_at,
            planned_due_at=planned_due_at,
            count=count,
        )

        pending_schedule_change.additional_properties = d
        return pending_schedule_change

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
