from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.project_details_conflict import ProjectDetailsConflict


T = TypeVar("T", bound="ProjectDetailsConflictResponse")


@_attrs_define
class ProjectDetailsConflictResponse:
    """
    Attributes:
        detail (str):
        conflicts (list['ProjectDetailsConflict']):
    """

    detail: str
    conflicts: list["ProjectDetailsConflict"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        detail = self.detail

        conflicts = []
        for conflicts_item_data in self.conflicts:
            conflicts_item = conflicts_item_data.to_dict()
            conflicts.append(conflicts_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "detail": detail,
                "conflicts": conflicts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.project_details_conflict import ProjectDetailsConflict

        d = dict(src_dict)
        detail = d.pop("detail")

        conflicts = []
        _conflicts = d.pop("conflicts")
        for conflicts_item_data in _conflicts:
            conflicts_item = ProjectDetailsConflict.from_dict(conflicts_item_data)

            conflicts.append(conflicts_item)

        project_details_conflict_response = cls(
            detail=detail,
            conflicts=conflicts,
        )

        project_details_conflict_response.additional_properties = d
        return project_details_conflict_response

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
