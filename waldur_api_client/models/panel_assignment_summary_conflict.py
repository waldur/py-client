import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

T = TypeVar("T", bound="PanelAssignmentSummaryConflict")


@_attrs_define
class PanelAssignmentSummaryConflict:
    """
    Attributes:
        uuid (UUID):
        proposal_uuid (UUID):
        proposal_name (str):
        user_uuid (UUID):
        user_full_name (str):
        coi_type (str):
        severity (str):
        detection_method (str):
        evidence_description (str):
        created (datetime.datetime):
    """

    uuid: UUID
    proposal_uuid: UUID
    proposal_name: str
    user_uuid: UUID
    user_full_name: str
    coi_type: str
    severity: str
    detection_method: str
    evidence_description: str
    created: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = str(self.uuid)

        proposal_uuid = str(self.proposal_uuid)

        proposal_name = self.proposal_name

        user_uuid = str(self.user_uuid)

        user_full_name = self.user_full_name

        coi_type = self.coi_type

        severity = self.severity

        detection_method = self.detection_method

        evidence_description = self.evidence_description

        created = self.created.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "proposal_uuid": proposal_uuid,
                "proposal_name": proposal_name,
                "user_uuid": user_uuid,
                "user_full_name": user_full_name,
                "coi_type": coi_type,
                "severity": severity,
                "detection_method": detection_method,
                "evidence_description": evidence_description,
                "created": created,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        proposal_uuid = UUID(d.pop("proposal_uuid"))

        proposal_name = d.pop("proposal_name")

        user_uuid = UUID(d.pop("user_uuid"))

        user_full_name = d.pop("user_full_name")

        coi_type = d.pop("coi_type")

        severity = d.pop("severity")

        detection_method = d.pop("detection_method")

        evidence_description = d.pop("evidence_description")

        created = isoparse(d.pop("created"))

        panel_assignment_summary_conflict = cls(
            uuid=uuid,
            proposal_uuid=proposal_uuid,
            proposal_name=proposal_name,
            user_uuid=user_uuid,
            user_full_name=user_full_name,
            coi_type=coi_type,
            severity=severity,
            detection_method=detection_method,
            evidence_description=evidence_description,
            created=created,
        )

        panel_assignment_summary_conflict.additional_properties = d
        return panel_assignment_summary_conflict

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
