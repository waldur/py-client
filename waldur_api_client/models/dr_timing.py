import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

if TYPE_CHECKING:
    from ..models.dr_artifact_timing import DRArtifactTiming
    from ..models.dr_stage_timing import DRStageTiming


T = TypeVar("T", bound="DRTiming")


@_attrs_define
class DRTiming:
    """
    Attributes:
        started_at (Union[None, datetime.datetime]):
        elapsed_seconds (Union[None, int]):
        stages (list['DRStageTiming']):
        artifacts (list['DRArtifactTiming']):
        eta_seconds (Union[None, int]):
        estimated_end (Union[None, datetime.datetime]):
    """

    started_at: Union[None, datetime.datetime]
    elapsed_seconds: Union[None, int]
    stages: list["DRStageTiming"]
    artifacts: list["DRArtifactTiming"]
    eta_seconds: Union[None, int]
    estimated_end: Union[None, datetime.datetime]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        started_at: Union[None, str]
        if isinstance(self.started_at, datetime.datetime):
            started_at = self.started_at.isoformat()
        else:
            started_at = self.started_at

        elapsed_seconds: Union[None, int]
        elapsed_seconds = self.elapsed_seconds

        stages = []
        for stages_item_data in self.stages:
            stages_item = stages_item_data.to_dict()
            stages.append(stages_item)

        artifacts = []
        for artifacts_item_data in self.artifacts:
            artifacts_item = artifacts_item_data.to_dict()
            artifacts.append(artifacts_item)

        eta_seconds: Union[None, int]
        eta_seconds = self.eta_seconds

        estimated_end: Union[None, str]
        if isinstance(self.estimated_end, datetime.datetime):
            estimated_end = self.estimated_end.isoformat()
        else:
            estimated_end = self.estimated_end

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "started_at": started_at,
                "elapsed_seconds": elapsed_seconds,
                "stages": stages,
                "artifacts": artifacts,
                "eta_seconds": eta_seconds,
                "estimated_end": estimated_end,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.dr_artifact_timing import DRArtifactTiming
        from ..models.dr_stage_timing import DRStageTiming

        d = dict(src_dict)

        def _parse_started_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_at_type_0 = isoparse(data)

                return started_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        started_at = _parse_started_at(d.pop("started_at"))

        def _parse_elapsed_seconds(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        elapsed_seconds = _parse_elapsed_seconds(d.pop("elapsed_seconds"))

        stages = []
        _stages = d.pop("stages")
        for stages_item_data in _stages:
            stages_item = DRStageTiming.from_dict(stages_item_data)

            stages.append(stages_item)

        artifacts = []
        _artifacts = d.pop("artifacts")
        for artifacts_item_data in _artifacts:
            artifacts_item = DRArtifactTiming.from_dict(artifacts_item_data)

            artifacts.append(artifacts_item)

        def _parse_eta_seconds(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        eta_seconds = _parse_eta_seconds(d.pop("eta_seconds"))

        def _parse_estimated_end(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                estimated_end_type_0 = isoparse(data)

                return estimated_end_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        estimated_end = _parse_estimated_end(d.pop("estimated_end"))

        dr_timing = cls(
            started_at=started_at,
            elapsed_seconds=elapsed_seconds,
            stages=stages,
            artifacts=artifacts,
            eta_seconds=eta_seconds,
            estimated_end=estimated_end,
        )

        dr_timing.additional_properties = d
        return dr_timing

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
