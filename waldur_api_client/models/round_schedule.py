import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.anchor_source_enum import AnchorSourceEnum
from ..models.decision_date_source_enum import DecisionDateSourceEnum

if TYPE_CHECKING:
    from ..models.day_off import DayOff
    from ..models.round_schedule_stage import RoundScheduleStage
    from ..models.round_schedule_step import RoundScheduleStep
    from ..models.working_calendar import WorkingCalendar


T = TypeVar("T", bound="RoundSchedule")


@_attrs_define
class RoundSchedule:
    """
    Attributes:
        round_uuid (UUID):
        round_name (str):
        anchor (datetime.datetime): When the plan starts.
        anchor_source (AnchorSourceEnum):
        decision_date (Union[None, datetime.datetime]):
        decision_date_source (Union[DecisionDateSourceEnum, None]):
        end (datetime.datetime): When the last stage ends.
        calendar (WorkingCalendar):
        steps (list['RoundScheduleStep']):
        stages (list['RoundScheduleStage']):
        critical_path (list[str]):
        days_off (list['DayOff']): Non-working days from the anchor to the end of the plan or the decision date; empty
            when the calendar does not count them.
        pending_changes_count (int):
    """

    round_uuid: UUID
    round_name: str
    anchor: datetime.datetime
    anchor_source: AnchorSourceEnum
    decision_date: Union[None, datetime.datetime]
    decision_date_source: Union[DecisionDateSourceEnum, None]
    end: datetime.datetime
    calendar: "WorkingCalendar"
    steps: list["RoundScheduleStep"]
    stages: list["RoundScheduleStage"]
    critical_path: list[str]
    days_off: list["DayOff"]
    pending_changes_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        round_uuid = str(self.round_uuid)

        round_name = self.round_name

        anchor = self.anchor.isoformat()

        anchor_source = self.anchor_source.value

        decision_date: Union[None, str]
        if isinstance(self.decision_date, datetime.datetime):
            decision_date = self.decision_date.isoformat()
        else:
            decision_date = self.decision_date

        decision_date_source: Union[None, str]
        if isinstance(self.decision_date_source, DecisionDateSourceEnum):
            decision_date_source = self.decision_date_source.value
        else:
            decision_date_source = self.decision_date_source

        end = self.end.isoformat()

        calendar = self.calendar.to_dict()

        steps = []
        for steps_item_data in self.steps:
            steps_item = steps_item_data.to_dict()
            steps.append(steps_item)

        stages = []
        for stages_item_data in self.stages:
            stages_item = stages_item_data.to_dict()
            stages.append(stages_item)

        critical_path = self.critical_path

        days_off = []
        for days_off_item_data in self.days_off:
            days_off_item = days_off_item_data.to_dict()
            days_off.append(days_off_item)

        pending_changes_count = self.pending_changes_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "round_uuid": round_uuid,
                "round_name": round_name,
                "anchor": anchor,
                "anchor_source": anchor_source,
                "decision_date": decision_date,
                "decision_date_source": decision_date_source,
                "end": end,
                "calendar": calendar,
                "steps": steps,
                "stages": stages,
                "critical_path": critical_path,
                "days_off": days_off,
                "pending_changes_count": pending_changes_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.day_off import DayOff
        from ..models.round_schedule_stage import RoundScheduleStage
        from ..models.round_schedule_step import RoundScheduleStep
        from ..models.working_calendar import WorkingCalendar

        d = dict(src_dict)
        round_uuid = UUID(d.pop("round_uuid"))

        round_name = d.pop("round_name")

        anchor = isoparse(d.pop("anchor"))

        anchor_source = AnchorSourceEnum(d.pop("anchor_source"))

        def _parse_decision_date(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decision_date_type_0 = isoparse(data)

                return decision_date_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        decision_date = _parse_decision_date(d.pop("decision_date"))

        def _parse_decision_date_source(data: object) -> Union[DecisionDateSourceEnum, None]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decision_date_source_type_0 = DecisionDateSourceEnum(data)

                return decision_date_source_type_0
            except:  # noqa: E722
                pass
            return cast(Union[DecisionDateSourceEnum, None], data)

        decision_date_source = _parse_decision_date_source(d.pop("decision_date_source"))

        end = isoparse(d.pop("end"))

        calendar = WorkingCalendar.from_dict(d.pop("calendar"))

        steps = []
        _steps = d.pop("steps")
        for steps_item_data in _steps:
            steps_item = RoundScheduleStep.from_dict(steps_item_data)

            steps.append(steps_item)

        stages = []
        _stages = d.pop("stages")
        for stages_item_data in _stages:
            stages_item = RoundScheduleStage.from_dict(stages_item_data)

            stages.append(stages_item)

        critical_path = cast(list[str], d.pop("critical_path"))

        days_off = []
        _days_off = d.pop("days_off")
        for days_off_item_data in _days_off:
            days_off_item = DayOff.from_dict(days_off_item_data)

            days_off.append(days_off_item)

        pending_changes_count = d.pop("pending_changes_count")

        round_schedule = cls(
            round_uuid=round_uuid,
            round_name=round_name,
            anchor=anchor,
            anchor_source=anchor_source,
            decision_date=decision_date,
            decision_date_source=decision_date_source,
            end=end,
            calendar=calendar,
            steps=steps,
            stages=stages,
            critical_path=critical_path,
            days_off=days_off,
            pending_changes_count=pending_changes_count,
        )

        round_schedule.additional_properties = d
        return round_schedule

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
