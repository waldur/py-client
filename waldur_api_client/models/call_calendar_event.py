import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.call_calendar_event_kind_enum import CallCalendarEventKindEnum
from ..models.round_schedule_source_enum import RoundScheduleSourceEnum
from ..models.round_schedule_warning_enum import RoundScheduleWarningEnum

T = TypeVar("T", bound="CallCalendarEvent")


@_attrs_define
class CallCalendarEvent:
    """
    Attributes:
        uid (str): Stable identifier of the event.
        kind (CallCalendarEventKindEnum):
        title (str):
        start (datetime.datetime):
        end (datetime.datetime): For a step, its due date; for a round's date, its start.
        all_day (bool):
        meeting (bool): A step run once per round for the whole round, such as a panel meeting.
        call_uuid (UUID):
        call_name (str):
        round_uuid (UUID):
        round_name (str):
        step_uuid (Union[None, UUID]):
        step_key (str):
        step_name (str):
        source (Union[None, RoundScheduleSourceEnum]):
        warnings (list[RoundScheduleWarningEnum]):
    """

    uid: str
    kind: CallCalendarEventKindEnum
    title: str
    start: datetime.datetime
    end: datetime.datetime
    all_day: bool
    meeting: bool
    call_uuid: UUID
    call_name: str
    round_uuid: UUID
    round_name: str
    step_uuid: Union[None, UUID]
    step_key: str
    step_name: str
    source: Union[None, RoundScheduleSourceEnum]
    warnings: list[RoundScheduleWarningEnum]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uid = self.uid

        kind = self.kind.value

        title = self.title

        start = self.start.isoformat()

        end = self.end.isoformat()

        all_day = self.all_day

        meeting = self.meeting

        call_uuid = str(self.call_uuid)

        call_name = self.call_name

        round_uuid = str(self.round_uuid)

        round_name = self.round_name

        step_uuid: Union[None, str]
        if isinstance(self.step_uuid, UUID):
            step_uuid = str(self.step_uuid)
        else:
            step_uuid = self.step_uuid

        step_key = self.step_key

        step_name = self.step_name

        source: Union[None, str]
        if isinstance(self.source, RoundScheduleSourceEnum):
            source = self.source.value
        else:
            source = self.source

        warnings = []
        for warnings_item_data in self.warnings:
            warnings_item = warnings_item_data.value
            warnings.append(warnings_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uid": uid,
                "kind": kind,
                "title": title,
                "start": start,
                "end": end,
                "all_day": all_day,
                "meeting": meeting,
                "call_uuid": call_uuid,
                "call_name": call_name,
                "round_uuid": round_uuid,
                "round_name": round_name,
                "step_uuid": step_uuid,
                "step_key": step_key,
                "step_name": step_name,
                "source": source,
                "warnings": warnings,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uid = d.pop("uid")

        kind = CallCalendarEventKindEnum(d.pop("kind"))

        title = d.pop("title")

        start = isoparse(d.pop("start"))

        end = isoparse(d.pop("end"))

        all_day = d.pop("all_day")

        meeting = d.pop("meeting")

        call_uuid = UUID(d.pop("call_uuid"))

        call_name = d.pop("call_name")

        round_uuid = UUID(d.pop("round_uuid"))

        round_name = d.pop("round_name")

        def _parse_step_uuid(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                step_uuid_type_0 = UUID(data)

                return step_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        step_uuid = _parse_step_uuid(d.pop("step_uuid"))

        step_key = d.pop("step_key")

        step_name = d.pop("step_name")

        def _parse_source(data: object) -> Union[None, RoundScheduleSourceEnum]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_type_0 = RoundScheduleSourceEnum(data)

                return source_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, RoundScheduleSourceEnum], data)

        source = _parse_source(d.pop("source"))

        warnings = []
        _warnings = d.pop("warnings")
        for warnings_item_data in _warnings:
            warnings_item = RoundScheduleWarningEnum(warnings_item_data)

            warnings.append(warnings_item)

        call_calendar_event = cls(
            uid=uid,
            kind=kind,
            title=title,
            start=start,
            end=end,
            all_day=all_day,
            meeting=meeting,
            call_uuid=call_uuid,
            call_name=call_name,
            round_uuid=round_uuid,
            round_name=round_name,
            step_uuid=step_uuid,
            step_key=step_key,
            step_name=step_name,
            source=source,
            warnings=warnings,
        )

        call_calendar_event.additional_properties = d
        return call_calendar_event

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
