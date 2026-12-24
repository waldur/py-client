from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.basis_enum import BasisEnum
from ..models.dr_plan_row_type_enum import DRPlanRowTypeEnum
from ..models.dr_recovery_phase_enum import DRRecoveryPhaseEnum

T = TypeVar("T", bound="DRRecoveryStage")


@_attrs_define
class DRRecoveryStage:
    """
    Attributes:
        key (str): transfer, restore, boot-<n>, checks, handover, or gate-<id>.
        kind (DRPlanRowTypeEnum):
        title (str):
        components (list[str]):
        estimate_seconds (int):
        basis (BasisEnum):
        notes (list[str]):
        gate (Union[None, str]): A gate stage's gate id.
        phase (Union[DRRecoveryPhaseEnum, None]): A boot stage's phase: infrastructure boots before the before-
            applications gates, applications after them. Null for other stages, and for every stage of a manifest whose
            components have no roles.
    """

    key: str
    kind: DRPlanRowTypeEnum
    title: str
    components: list[str]
    estimate_seconds: int
    basis: BasisEnum
    notes: list[str]
    gate: Union[None, str]
    phase: Union[DRRecoveryPhaseEnum, None]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        kind = self.kind.value

        title = self.title

        components = self.components

        estimate_seconds = self.estimate_seconds

        basis = self.basis.value

        notes = self.notes

        gate: Union[None, str]
        gate = self.gate

        phase: Union[None, str]
        if isinstance(self.phase, DRRecoveryPhaseEnum):
            phase = self.phase.value
        else:
            phase = self.phase

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "kind": kind,
                "title": title,
                "components": components,
                "estimate_seconds": estimate_seconds,
                "basis": basis,
                "notes": notes,
                "gate": gate,
                "phase": phase,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        kind = DRPlanRowTypeEnum(d.pop("kind"))

        title = d.pop("title")

        components = cast(list[str], d.pop("components"))

        estimate_seconds = d.pop("estimate_seconds")

        basis = BasisEnum(d.pop("basis"))

        notes = cast(list[str], d.pop("notes"))

        def _parse_gate(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        gate = _parse_gate(d.pop("gate"))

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

        dr_recovery_stage = cls(
            key=key,
            kind=kind,
            title=title,
            components=components,
            estimate_seconds=estimate_seconds,
            basis=basis,
            notes=notes,
            gate=gate,
            phase=phase,
        )

        dr_recovery_stage.additional_properties = d
        return dr_recovery_stage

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
