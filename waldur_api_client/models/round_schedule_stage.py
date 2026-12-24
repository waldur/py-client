import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

T = TypeVar("T", bound="RoundScheduleStage")


@_attrs_define
class RoundScheduleStage:
    """
    Attributes:
        stage (int):
        steps (list[str]):
        start (datetime.datetime):
        end (datetime.datetime):
    """

    stage: int
    steps: list[str]
    start: datetime.datetime
    end: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stage = self.stage

        steps = self.steps

        start = self.start.isoformat()

        end = self.end.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "stage": stage,
                "steps": steps,
                "start": start,
                "end": end,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        stage = d.pop("stage")

        steps = cast(list[str], d.pop("steps"))

        start = isoparse(d.pop("start"))

        end = isoparse(d.pop("end"))

        round_schedule_stage = cls(
            stage=stage,
            steps=steps,
            start=start,
            end=end,
        )

        round_schedule_stage.additional_properties = d
        return round_schedule_stage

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
