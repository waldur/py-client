from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dr_plan_row_stage_enum import DRPlanRowStageEnum
from ..models.dr_plan_row_type_enum import DRPlanRowTypeEnum
from ..models.dr_recovery_phase_enum import DRRecoveryPhaseEnum

if TYPE_CHECKING:
    from ..models.dr_gate import DRGate


T = TypeVar("T", bound="DRPlanRow")


@_attrs_define
class DRPlanRow:
    """
    Attributes:
        type_ (DRPlanRowTypeEnum):
        key (str): A step's key (freeze, capture, transfer, restore, boot-<n>, checks, switchover, handover, teardown,
            decommission) or gate:<uuid>.
        stage (DRPlanRowStageEnum):
        title (str):
        level (Union[None, int]): A boot step's level in the dependency DAG; a before-level gate's level.
        phase (Union[DRRecoveryPhaseEnum, None]): A boot step's phase; null without component roles.
        components (list[str]):
        estimate_seconds (Union[None, int]): A step's estimate; null when unknown and for gates.
        gate (Union['DRGate', None]): A gate row's gate; null for a step.
    """

    type_: DRPlanRowTypeEnum
    key: str
    stage: DRPlanRowStageEnum
    title: str
    level: Union[None, int]
    phase: Union[DRRecoveryPhaseEnum, None]
    components: list[str]
    estimate_seconds: Union[None, int]
    gate: Union["DRGate", None]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.dr_gate import DRGate

        type_ = self.type_.value

        key = self.key

        stage = self.stage.value

        title = self.title

        level: Union[None, int]
        level = self.level

        phase: Union[None, str]
        if isinstance(self.phase, DRRecoveryPhaseEnum):
            phase = self.phase.value
        else:
            phase = self.phase

        components = self.components

        estimate_seconds: Union[None, int]
        estimate_seconds = self.estimate_seconds

        gate: Union[None, dict[str, Any]]
        if isinstance(self.gate, DRGate):
            gate = self.gate.to_dict()
        else:
            gate = self.gate

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "key": key,
                "stage": stage,
                "title": title,
                "level": level,
                "phase": phase,
                "components": components,
                "estimate_seconds": estimate_seconds,
                "gate": gate,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.dr_gate import DRGate

        d = dict(src_dict)
        type_ = DRPlanRowTypeEnum(d.pop("type"))

        key = d.pop("key")

        stage = DRPlanRowStageEnum(d.pop("stage"))

        title = d.pop("title")

        def _parse_level(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        level = _parse_level(d.pop("level"))

        def _parse_phase(data: object) -> Union[DRRecoveryPhaseEnum, None]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                phase_type_0 = DRRecoveryPhaseEnum(data)

                return phase_type_0
            except:  # noqa: E722
                pass
            return cast(Union[DRRecoveryPhaseEnum, None], data)

        phase = _parse_phase(d.pop("phase"))

        components = cast(list[str], d.pop("components"))

        def _parse_estimate_seconds(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        estimate_seconds = _parse_estimate_seconds(d.pop("estimate_seconds"))

        def _parse_gate(data: object) -> Union["DRGate", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                gate_type_1 = DRGate.from_dict(data)

                return gate_type_1
            except:  # noqa: E722
                pass
            return cast(Union["DRGate", None], data)

        gate = _parse_gate(d.pop("gate"))

        dr_plan_row = cls(
            type_=type_,
            key=key,
            stage=stage,
            title=title,
            level=level,
            phase=phase,
            components=components,
            estimate_seconds=estimate_seconds,
            gate=gate,
        )

        dr_plan_row.additional_properties = d
        return dr_plan_row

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
