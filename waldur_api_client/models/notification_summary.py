from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="NotificationSummary")


@_attrs_define
class NotificationSummary:
    """
    Attributes:
        unseen (int): Notifications the user has not opened.
        new_since_last_visit (int): Notifications created since the user last opened the list.
    """

    unseen: int
    new_since_last_visit: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unseen = self.unseen

        new_since_last_visit = self.new_since_last_visit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "unseen": unseen,
                "new_since_last_visit": new_since_last_visit,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        unseen = d.pop("unseen")

        new_since_last_visit = d.pop("new_since_last_visit")

        notification_summary = cls(
            unseen=unseen,
            new_since_last_visit=new_since_last_visit,
        )

        notification_summary.additional_properties = d
        return notification_summary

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
