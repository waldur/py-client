import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

T = TypeVar("T", bound="ExtendContributionApprovalRequest")


@_attrs_define
class ExtendContributionApprovalRequest:
    """
    Attributes:
        approval_uuid (UUID): The pending approval to give another due date.
        due_at (datetime.datetime): When the approver is to answer by, in the future.
    """

    approval_uuid: UUID
    due_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        approval_uuid = str(self.approval_uuid)

        due_at = self.due_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "approval_uuid": approval_uuid,
                "due_at": due_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        approval_uuid = UUID(d.pop("approval_uuid"))

        due_at = isoparse(d.pop("due_at"))

        extend_contribution_approval_request = cls(
            approval_uuid=approval_uuid,
            due_at=due_at,
        )

        extend_contribution_approval_request.additional_properties = d
        return extend_contribution_approval_request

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
