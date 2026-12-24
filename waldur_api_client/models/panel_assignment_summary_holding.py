import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.blank_enum import BlankEnum
from ..models.pick_approval_state_enum import PickApprovalStateEnum
from ..models.report_state_enum import ReportStateEnum

T = TypeVar("T", bound="PanelAssignmentSummaryHolding")


@_attrs_define
class PanelAssignmentSummaryHolding:
    """
    Attributes:
        proposal_uuid (UUID):
        proposal_name (str):
        proposal_slug (str):
        role_uuid (UUID):
        role_name (str):
        is_lead (bool):
        approval_state (Union[BlankEnum, PickApprovalStateEnum]):
        report_state (Union[None, ReportStateEnum]): The holder's report on the proposal, through this role since it was
            given to them: due while a contribution of theirs is open, submitted once one is in and none is open. Null
            before a step of the role starts, and for a holder with no contribution of their own on it (a second, on a step
            for the lead alone).
        report_due_at (Union[None, datetime.datetime]): When the report is due: the open contribution's due date, else
            its step's deadline. Null unless the report is due.
    """

    proposal_uuid: UUID
    proposal_name: str
    proposal_slug: str
    role_uuid: UUID
    role_name: str
    is_lead: bool
    approval_state: Union[BlankEnum, PickApprovalStateEnum]
    report_state: Union[None, ReportStateEnum]
    report_due_at: Union[None, datetime.datetime]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        proposal_uuid = str(self.proposal_uuid)

        proposal_name = self.proposal_name

        proposal_slug = self.proposal_slug

        role_uuid = str(self.role_uuid)

        role_name = self.role_name

        is_lead = self.is_lead

        approval_state: str
        if isinstance(self.approval_state, PickApprovalStateEnum):
            approval_state = self.approval_state.value
        else:
            approval_state = self.approval_state.value

        report_state: Union[None, str]
        if isinstance(self.report_state, ReportStateEnum):
            report_state = self.report_state.value
        else:
            report_state = self.report_state

        report_due_at: Union[None, str]
        if isinstance(self.report_due_at, datetime.datetime):
            report_due_at = self.report_due_at.isoformat()
        else:
            report_due_at = self.report_due_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "proposal_uuid": proposal_uuid,
                "proposal_name": proposal_name,
                "proposal_slug": proposal_slug,
                "role_uuid": role_uuid,
                "role_name": role_name,
                "is_lead": is_lead,
                "approval_state": approval_state,
                "report_state": report_state,
                "report_due_at": report_due_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        proposal_uuid = UUID(d.pop("proposal_uuid"))

        proposal_name = d.pop("proposal_name")

        proposal_slug = d.pop("proposal_slug")

        role_uuid = UUID(d.pop("role_uuid"))

        role_name = d.pop("role_name")

        is_lead = d.pop("is_lead")

        def _parse_approval_state(data: object) -> Union[BlankEnum, PickApprovalStateEnum]:
            try:
                if not isinstance(data, str):
                    raise TypeError()
                approval_state_type_0 = PickApprovalStateEnum(data)

                return approval_state_type_0
            except:  # noqa: E722
                pass
            if not isinstance(data, str):
                raise TypeError()
            approval_state_type_1 = BlankEnum(data)

            return approval_state_type_1

        approval_state = _parse_approval_state(d.pop("approval_state"))

        def _parse_report_state(data: object) -> Union[None, ReportStateEnum]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                report_state_type_0 = ReportStateEnum(data)

                return report_state_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, ReportStateEnum], data)

        report_state = _parse_report_state(d.pop("report_state"))

        def _parse_report_due_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                report_due_at_type_0 = isoparse(data)

                return report_due_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        report_due_at = _parse_report_due_at(d.pop("report_due_at"))

        panel_assignment_summary_holding = cls(
            proposal_uuid=proposal_uuid,
            proposal_name=proposal_name,
            proposal_slug=proposal_slug,
            role_uuid=role_uuid,
            role_name=role_name,
            is_lead=is_lead,
            approval_state=approval_state,
            report_state=report_state,
            report_due_at=report_due_at,
        )

        panel_assignment_summary_holding.additional_properties = d
        return panel_assignment_summary_holding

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
