from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PanelAssignmentSummaryGap")


@_attrs_define
class PanelAssignmentSummaryGap:
    """
    Attributes:
        proposal_uuid (UUID):
        proposal_name (str):
        proposal_slug (str):
        panel_uuid (UUID):
        panel_name (str):
        role_uuid (UUID):
        role_name (str):
        holders (int): Holders not revoked, picks waiting for approval included.
        min_holders (int):
        proposed (int): Picks waiting for approval.
        missing_holders (int):
        missing_lead (bool):
    """

    proposal_uuid: UUID
    proposal_name: str
    proposal_slug: str
    panel_uuid: UUID
    panel_name: str
    role_uuid: UUID
    role_name: str
    holders: int
    min_holders: int
    proposed: int
    missing_holders: int
    missing_lead: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        proposal_uuid = str(self.proposal_uuid)

        proposal_name = self.proposal_name

        proposal_slug = self.proposal_slug

        panel_uuid = str(self.panel_uuid)

        panel_name = self.panel_name

        role_uuid = str(self.role_uuid)

        role_name = self.role_name

        holders = self.holders

        min_holders = self.min_holders

        proposed = self.proposed

        missing_holders = self.missing_holders

        missing_lead = self.missing_lead

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "proposal_uuid": proposal_uuid,
                "proposal_name": proposal_name,
                "proposal_slug": proposal_slug,
                "panel_uuid": panel_uuid,
                "panel_name": panel_name,
                "role_uuid": role_uuid,
                "role_name": role_name,
                "holders": holders,
                "min_holders": min_holders,
                "proposed": proposed,
                "missing_holders": missing_holders,
                "missing_lead": missing_lead,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        proposal_uuid = UUID(d.pop("proposal_uuid"))

        proposal_name = d.pop("proposal_name")

        proposal_slug = d.pop("proposal_slug")

        panel_uuid = UUID(d.pop("panel_uuid"))

        panel_name = d.pop("panel_name")

        role_uuid = UUID(d.pop("role_uuid"))

        role_name = d.pop("role_name")

        holders = d.pop("holders")

        min_holders = d.pop("min_holders")

        proposed = d.pop("proposed")

        missing_holders = d.pop("missing_holders")

        missing_lead = d.pop("missing_lead")

        panel_assignment_summary_gap = cls(
            proposal_uuid=proposal_uuid,
            proposal_name=proposal_name,
            proposal_slug=proposal_slug,
            panel_uuid=panel_uuid,
            panel_name=panel_name,
            role_uuid=role_uuid,
            role_name=role_name,
            holders=holders,
            min_holders=min_holders,
            proposed=proposed,
            missing_holders=missing_holders,
            missing_lead=missing_lead,
        )

        panel_assignment_summary_gap.additional_properties = d
        return panel_assignment_summary_gap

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
