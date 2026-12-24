from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.panel_assignment_summary_conflict import PanelAssignmentSummaryConflict
    from ..models.panel_assignment_summary_expert import PanelAssignmentSummaryExpert
    from ..models.panel_assignment_summary_gap import PanelAssignmentSummaryGap


T = TypeVar("T", bound="PanelAssignmentSummary")


@_attrs_define
class PanelAssignmentSummary:
    """
    Attributes:
        round_uuid (UUID):
        round_name (str):
        workload_limit (Union[None, int]):
        experts (list['PanelAssignmentSummaryExpert']):
        gaps (list['PanelAssignmentSummaryGap']): Proposals of the panel short of a role's required holders, or without
            its lead.
        pending_conflicts (Union[None, list['PanelAssignmentSummaryConflict']]): Conflicts of interest recorded and not
            yet reviewed (pending) between the panel's experts and its proposals of the round. Null for a reader not
            overseeing the call.
    """

    round_uuid: UUID
    round_name: str
    workload_limit: Union[None, int]
    experts: list["PanelAssignmentSummaryExpert"]
    gaps: list["PanelAssignmentSummaryGap"]
    pending_conflicts: Union[None, list["PanelAssignmentSummaryConflict"]]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        round_uuid = str(self.round_uuid)

        round_name = self.round_name

        workload_limit: Union[None, int]
        workload_limit = self.workload_limit

        experts = []
        for experts_item_data in self.experts:
            experts_item = experts_item_data.to_dict()
            experts.append(experts_item)

        gaps = []
        for gaps_item_data in self.gaps:
            gaps_item = gaps_item_data.to_dict()
            gaps.append(gaps_item)

        pending_conflicts: Union[None, list[dict[str, Any]]]
        if isinstance(self.pending_conflicts, list):
            pending_conflicts = []
            for pending_conflicts_type_0_item_data in self.pending_conflicts:
                pending_conflicts_type_0_item = pending_conflicts_type_0_item_data.to_dict()
                pending_conflicts.append(pending_conflicts_type_0_item)

        else:
            pending_conflicts = self.pending_conflicts

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "round_uuid": round_uuid,
                "round_name": round_name,
                "workload_limit": workload_limit,
                "experts": experts,
                "gaps": gaps,
                "pending_conflicts": pending_conflicts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.panel_assignment_summary_conflict import PanelAssignmentSummaryConflict
        from ..models.panel_assignment_summary_expert import PanelAssignmentSummaryExpert
        from ..models.panel_assignment_summary_gap import PanelAssignmentSummaryGap

        d = dict(src_dict)
        round_uuid = UUID(d.pop("round_uuid"))

        round_name = d.pop("round_name")

        def _parse_workload_limit(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        workload_limit = _parse_workload_limit(d.pop("workload_limit"))

        experts = []
        _experts = d.pop("experts")
        for experts_item_data in _experts:
            experts_item = PanelAssignmentSummaryExpert.from_dict(experts_item_data)

            experts.append(experts_item)

        gaps = []
        _gaps = d.pop("gaps")
        for gaps_item_data in _gaps:
            gaps_item = PanelAssignmentSummaryGap.from_dict(gaps_item_data)

            gaps.append(gaps_item)

        def _parse_pending_conflicts(data: object) -> Union[None, list["PanelAssignmentSummaryConflict"]]:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                pending_conflicts_type_0 = []
                _pending_conflicts_type_0 = data
                for pending_conflicts_type_0_item_data in _pending_conflicts_type_0:
                    pending_conflicts_type_0_item = PanelAssignmentSummaryConflict.from_dict(
                        pending_conflicts_type_0_item_data
                    )

                    pending_conflicts_type_0.append(pending_conflicts_type_0_item)

                return pending_conflicts_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, list["PanelAssignmentSummaryConflict"]], data)

        pending_conflicts = _parse_pending_conflicts(d.pop("pending_conflicts"))

        panel_assignment_summary = cls(
            round_uuid=round_uuid,
            round_name=round_name,
            workload_limit=workload_limit,
            experts=experts,
            gaps=gaps,
            pending_conflicts=pending_conflicts,
        )

        panel_assignment_summary.additional_properties = d
        return panel_assignment_summary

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
