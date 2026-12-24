import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

T = TypeVar("T", bound="ExtendContributionsRequest")


@_attrs_define
class ExtendContributionsRequest:
    """
    Attributes:
        contribution_uuids (list[UUID]): The open contributions of the call's proposals to give more time.
        due_at (datetime.datetime): Their new due date: in the future, and later than the deadline of each one's step.
    """

    contribution_uuids: list[UUID]
    due_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        contribution_uuids = []
        for contribution_uuids_item_data in self.contribution_uuids:
            contribution_uuids_item = str(contribution_uuids_item_data)
            contribution_uuids.append(contribution_uuids_item)

        due_at = self.due_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "contribution_uuids": contribution_uuids,
                "due_at": due_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        contribution_uuids = []
        _contribution_uuids = d.pop("contribution_uuids")
        for contribution_uuids_item_data in _contribution_uuids:
            contribution_uuids_item = UUID(contribution_uuids_item_data)

            contribution_uuids.append(contribution_uuids_item)

        due_at = isoparse(d.pop("due_at"))

        extend_contributions_request = cls(
            contribution_uuids=contribution_uuids,
            due_at=due_at,
        )

        extend_contributions_request.additional_properties = d
        return extend_contributions_request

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
