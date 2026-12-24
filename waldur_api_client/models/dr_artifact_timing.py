import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

T = TypeVar("T", bound="DRArtifactTiming")


@_attrs_define
class DRArtifactTiming:
    """
    Attributes:
        artifact (str):
        component (Union[None, str]):
        started_at (datetime.datetime):
        finished_at (Union[None, datetime.datetime]):
        seconds (int):
        bytes_ (Union[None, int]):
        step (Union[None, str]):
        bytes_done (Union[None, int]):
        bytes_total (Union[None, int]):
    """

    artifact: str
    component: Union[None, str]
    started_at: datetime.datetime
    finished_at: Union[None, datetime.datetime]
    seconds: int
    bytes_: Union[None, int]
    step: Union[None, str]
    bytes_done: Union[None, int]
    bytes_total: Union[None, int]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        artifact = self.artifact

        component: Union[None, str]
        component = self.component

        started_at = self.started_at.isoformat()

        finished_at: Union[None, str]
        if isinstance(self.finished_at, datetime.datetime):
            finished_at = self.finished_at.isoformat()
        else:
            finished_at = self.finished_at

        seconds = self.seconds

        bytes_: Union[None, int]
        bytes_ = self.bytes_

        step: Union[None, str]
        step = self.step

        bytes_done: Union[None, int]
        bytes_done = self.bytes_done

        bytes_total: Union[None, int]
        bytes_total = self.bytes_total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "artifact": artifact,
                "component": component,
                "started_at": started_at,
                "finished_at": finished_at,
                "seconds": seconds,
                "bytes": bytes_,
                "step": step,
                "bytes_done": bytes_done,
                "bytes_total": bytes_total,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        artifact = d.pop("artifact")

        def _parse_component(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        component = _parse_component(d.pop("component"))

        started_at = isoparse(d.pop("started_at"))

        def _parse_finished_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                finished_at_type_0 = isoparse(data)

                return finished_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        finished_at = _parse_finished_at(d.pop("finished_at"))

        seconds = d.pop("seconds")

        def _parse_bytes_(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        bytes_ = _parse_bytes_(d.pop("bytes"))

        def _parse_step(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        step = _parse_step(d.pop("step"))

        def _parse_bytes_done(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        bytes_done = _parse_bytes_done(d.pop("bytes_done"))

        def _parse_bytes_total(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        bytes_total = _parse_bytes_total(d.pop("bytes_total"))

        dr_artifact_timing = cls(
            artifact=artifact,
            component=component,
            started_at=started_at,
            finished_at=finished_at,
            seconds=seconds,
            bytes_=bytes_,
            step=step,
            bytes_done=bytes_done,
            bytes_total=bytes_total,
        )

        dr_artifact_timing.additional_properties = d
        return dr_artifact_timing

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
