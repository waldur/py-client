import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.round_schedule_source_enum import RoundScheduleSourceEnum
from ..models.round_schedule_warning_enum import RoundScheduleWarningEnum

if TYPE_CHECKING:
    from ..models.pending_schedule_change import PendingScheduleChange


T = TypeVar("T", bound="RoundScheduleStep")


@_attrs_define
class RoundScheduleStep:
    """
    Attributes:
        step_uuid (UUID):
        key (str):
        name (str):
        kind (str):
        round_scoped (bool):
        stage (int):
        start (datetime.datetime): Planned start of the step.
        due_at (Union[None, datetime.datetime]): Planned due date; null without a duration.
        source (Union[None, RoundScheduleSourceEnum]): Where the due date comes from.
        duration_in_days (Union[None, int]): The duration that applies in this round.
        call_duration_in_days (Union[None, int]):
        round_duration_in_days (Union[None, int]):
        fixed_due_at (Union[None, datetime.datetime]): The round's fixed due date as set, before any move off a non-
            working day.
        warnings (list[RoundScheduleWarningEnum]):
        conditional (bool): The step runs only on some proposals; planned as if taken.
        critical (bool): The longest step of its stage, which ends the stage.
        proposals_at_step (int):
        pending_changes (list['PendingScheduleChange']): Deadlines of proposals at the step the schedule would now set
            differently; moved by apply_schedule.
    """

    step_uuid: UUID
    key: str
    name: str
    kind: str
    round_scoped: bool
    stage: int
    start: datetime.datetime
    due_at: Union[None, datetime.datetime]
    source: Union[None, RoundScheduleSourceEnum]
    duration_in_days: Union[None, int]
    call_duration_in_days: Union[None, int]
    round_duration_in_days: Union[None, int]
    fixed_due_at: Union[None, datetime.datetime]
    warnings: list[RoundScheduleWarningEnum]
    conditional: bool
    critical: bool
    proposals_at_step: int
    pending_changes: list["PendingScheduleChange"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        step_uuid = str(self.step_uuid)

        key = self.key

        name = self.name

        kind = self.kind

        round_scoped = self.round_scoped

        stage = self.stage

        start = self.start.isoformat()

        due_at: Union[None, str]
        if isinstance(self.due_at, datetime.datetime):
            due_at = self.due_at.isoformat()
        else:
            due_at = self.due_at

        source: Union[None, str]
        if isinstance(self.source, RoundScheduleSourceEnum):
            source = self.source.value
        else:
            source = self.source

        duration_in_days: Union[None, int]
        duration_in_days = self.duration_in_days

        call_duration_in_days: Union[None, int]
        call_duration_in_days = self.call_duration_in_days

        round_duration_in_days: Union[None, int]
        round_duration_in_days = self.round_duration_in_days

        fixed_due_at: Union[None, str]
        if isinstance(self.fixed_due_at, datetime.datetime):
            fixed_due_at = self.fixed_due_at.isoformat()
        else:
            fixed_due_at = self.fixed_due_at

        warnings = []
        for warnings_item_data in self.warnings:
            warnings_item = warnings_item_data.value
            warnings.append(warnings_item)

        conditional = self.conditional

        critical = self.critical

        proposals_at_step = self.proposals_at_step

        pending_changes = []
        for pending_changes_item_data in self.pending_changes:
            pending_changes_item = pending_changes_item_data.to_dict()
            pending_changes.append(pending_changes_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "step_uuid": step_uuid,
                "key": key,
                "name": name,
                "kind": kind,
                "round_scoped": round_scoped,
                "stage": stage,
                "start": start,
                "due_at": due_at,
                "source": source,
                "duration_in_days": duration_in_days,
                "call_duration_in_days": call_duration_in_days,
                "round_duration_in_days": round_duration_in_days,
                "fixed_due_at": fixed_due_at,
                "warnings": warnings,
                "conditional": conditional,
                "critical": critical,
                "proposals_at_step": proposals_at_step,
                "pending_changes": pending_changes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.pending_schedule_change import PendingScheduleChange

        d = dict(src_dict)
        step_uuid = UUID(d.pop("step_uuid"))

        key = d.pop("key")

        name = d.pop("name")

        kind = d.pop("kind")

        round_scoped = d.pop("round_scoped")

        stage = d.pop("stage")

        start = isoparse(d.pop("start"))

        def _parse_due_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                due_at_type_0 = isoparse(data)

                return due_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        due_at = _parse_due_at(d.pop("due_at"))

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

        def _parse_duration_in_days(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        duration_in_days = _parse_duration_in_days(d.pop("duration_in_days"))

        def _parse_call_duration_in_days(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        call_duration_in_days = _parse_call_duration_in_days(d.pop("call_duration_in_days"))

        def _parse_round_duration_in_days(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        round_duration_in_days = _parse_round_duration_in_days(d.pop("round_duration_in_days"))

        def _parse_fixed_due_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                fixed_due_at_type_0 = isoparse(data)

                return fixed_due_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        fixed_due_at = _parse_fixed_due_at(d.pop("fixed_due_at"))

        warnings = []
        _warnings = d.pop("warnings")
        for warnings_item_data in _warnings:
            warnings_item = RoundScheduleWarningEnum(warnings_item_data)

            warnings.append(warnings_item)

        conditional = d.pop("conditional")

        critical = d.pop("critical")

        proposals_at_step = d.pop("proposals_at_step")

        pending_changes = []
        _pending_changes = d.pop("pending_changes")
        for pending_changes_item_data in _pending_changes:
            pending_changes_item = PendingScheduleChange.from_dict(pending_changes_item_data)

            pending_changes.append(pending_changes_item)

        round_schedule_step = cls(
            step_uuid=step_uuid,
            key=key,
            name=name,
            kind=kind,
            round_scoped=round_scoped,
            stage=stage,
            start=start,
            due_at=due_at,
            source=source,
            duration_in_days=duration_in_days,
            call_duration_in_days=call_duration_in_days,
            round_duration_in_days=round_duration_in_days,
            fixed_due_at=fixed_due_at,
            warnings=warnings,
            conditional=conditional,
            critical=critical,
            proposals_at_step=proposals_at_step,
            pending_changes=pending_changes,
        )

        round_schedule_step.additional_properties = d
        return round_schedule_step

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
