import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

if TYPE_CHECKING:
    from ..models.call_calendar_event import CallCalendarEvent
    from ..models.day_off import DayOff
    from ..models.working_calendar import WorkingCalendar


T = TypeVar("T", bound="CallCalendar")


@_attrs_define
class CallCalendar:
    """
    Attributes:
        start (datetime.date):
        end (datetime.date):
        calendar (WorkingCalendar):
        events (list['CallCalendarEvent']):
        days_off (list['DayOff']): Non-working days in the range; empty when the calendar does not count them.
    """

    start: datetime.date
    end: datetime.date
    calendar: "WorkingCalendar"
    events: list["CallCalendarEvent"]
    days_off: list["DayOff"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        start = self.start.isoformat()

        end = self.end.isoformat()

        calendar = self.calendar.to_dict()

        events = []
        for events_item_data in self.events:
            events_item = events_item_data.to_dict()
            events.append(events_item)

        days_off = []
        for days_off_item_data in self.days_off:
            days_off_item = days_off_item_data.to_dict()
            days_off.append(days_off_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "start": start,
                "end": end,
                "calendar": calendar,
                "events": events,
                "days_off": days_off,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.call_calendar_event import CallCalendarEvent
        from ..models.day_off import DayOff
        from ..models.working_calendar import WorkingCalendar

        d = dict(src_dict)
        start = isoparse(d.pop("start")).date()

        end = isoparse(d.pop("end")).date()

        calendar = WorkingCalendar.from_dict(d.pop("calendar"))

        events = []
        _events = d.pop("events")
        for events_item_data in _events:
            events_item = CallCalendarEvent.from_dict(events_item_data)

            events.append(events_item)

        days_off = []
        _days_off = d.pop("days_off")
        for days_off_item_data in _days_off:
            days_off_item = DayOff.from_dict(days_off_item_data)

            days_off.append(days_off_item)

        call_calendar = cls(
            start=start,
            end=end,
            calendar=calendar,
            events=events,
            days_off=days_off,
        )

        call_calendar.additional_properties = d
        return call_calendar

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
