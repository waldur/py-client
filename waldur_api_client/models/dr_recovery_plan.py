from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dr_recovery_plan_source_enum import DRRecoveryPlanSourceEnum

if TYPE_CHECKING:
    from ..models.dr_recovery_gap import DRRecoveryGap
    from ..models.dr_recovery_stage import DRRecoveryStage


T = TypeVar("T", bound="DRRecoveryPlan")


@_attrs_define
class DRRecoveryPlan:
    """
    Attributes:
        source (DRRecoveryPlanSourceEnum):
        revision (Union[None, str]):
        target (str):
        stages (list['DRRecoveryStage']):
        estimate_seconds (int):
        rto_seconds (Union[None, int]):
        within_rto (Union[None, bool]): Null when no RTO is declared.
        gaps (list['DRRecoveryGap']):
        errors (list[str]):
        notes (list[str]): How the plan was derived, where it departs from the usual.
    """

    source: DRRecoveryPlanSourceEnum
    revision: Union[None, str]
    target: str
    stages: list["DRRecoveryStage"]
    estimate_seconds: int
    rto_seconds: Union[None, int]
    within_rto: Union[None, bool]
    gaps: list["DRRecoveryGap"]
    errors: list[str]
    notes: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source = self.source.value

        revision: Union[None, str]
        revision = self.revision

        target = self.target

        stages = []
        for stages_item_data in self.stages:
            stages_item = stages_item_data.to_dict()
            stages.append(stages_item)

        estimate_seconds = self.estimate_seconds

        rto_seconds: Union[None, int]
        rto_seconds = self.rto_seconds

        within_rto: Union[None, bool]
        within_rto = self.within_rto

        gaps = []
        for gaps_item_data in self.gaps:
            gaps_item = gaps_item_data.to_dict()
            gaps.append(gaps_item)

        errors = self.errors

        notes = self.notes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "source": source,
                "revision": revision,
                "target": target,
                "stages": stages,
                "estimate_seconds": estimate_seconds,
                "rto_seconds": rto_seconds,
                "within_rto": within_rto,
                "gaps": gaps,
                "errors": errors,
                "notes": notes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.dr_recovery_gap import DRRecoveryGap
        from ..models.dr_recovery_stage import DRRecoveryStage

        d = dict(src_dict)
        source = DRRecoveryPlanSourceEnum(d.pop("source"))

        def _parse_revision(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        revision = _parse_revision(d.pop("revision"))

        target = d.pop("target")

        stages = []
        _stages = d.pop("stages")
        for stages_item_data in _stages:
            stages_item = DRRecoveryStage.from_dict(stages_item_data)

            stages.append(stages_item)

        estimate_seconds = d.pop("estimate_seconds")

        def _parse_rto_seconds(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        rto_seconds = _parse_rto_seconds(d.pop("rto_seconds"))

        def _parse_within_rto(data: object) -> Union[None, bool]:
            if data is None:
                return data
            return cast(Union[None, bool], data)

        within_rto = _parse_within_rto(d.pop("within_rto"))

        gaps = []
        _gaps = d.pop("gaps")
        for gaps_item_data in _gaps:
            gaps_item = DRRecoveryGap.from_dict(gaps_item_data)

            gaps.append(gaps_item)

        errors = cast(list[str], d.pop("errors"))

        notes = cast(list[str], d.pop("notes"))

        dr_recovery_plan = cls(
            source=source,
            revision=revision,
            target=target,
            stages=stages,
            estimate_seconds=estimate_seconds,
            rto_seconds=rto_seconds,
            within_rto=within_rto,
            gaps=gaps,
            errors=errors,
            notes=notes,
        )

        dr_recovery_plan.additional_properties = d
        return dr_recovery_plan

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
