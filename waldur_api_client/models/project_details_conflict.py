from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.project_details_conflict_value_type_0 import ProjectDetailsConflictValueType0


T = TypeVar("T", bound="ProjectDetailsConflict")


@_attrs_define
class ProjectDetailsConflict:
    """
    Attributes:
        field (str):
        value (Union['ProjectDetailsConflictValueType0', None]): The field's value as it is now.
        saved_by_name (Union[None, str]): Who saved it. Null when unknown or not shown to the caller.
    """

    field: str
    value: Union["ProjectDetailsConflictValueType0", None]
    saved_by_name: Union[None, str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.project_details_conflict_value_type_0 import ProjectDetailsConflictValueType0

        field = self.field

        value: Union[None, dict[str, Any]]
        if isinstance(self.value, ProjectDetailsConflictValueType0):
            value = self.value.to_dict()
        else:
            value = self.value

        saved_by_name: Union[None, str]
        saved_by_name = self.saved_by_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "field": field,
                "value": value,
                "saved_by_name": saved_by_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.project_details_conflict_value_type_0 import ProjectDetailsConflictValueType0

        d = dict(src_dict)
        field = d.pop("field")

        def _parse_value(data: object) -> Union["ProjectDetailsConflictValueType0", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                value_type_0 = ProjectDetailsConflictValueType0.from_dict(data)

                return value_type_0
            except:  # noqa: E722
                pass
            return cast(Union["ProjectDetailsConflictValueType0", None], data)

        value = _parse_value(d.pop("value"))

        def _parse_saved_by_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        saved_by_name = _parse_saved_by_name(d.pop("saved_by_name"))

        project_details_conflict = cls(
            field=field,
            value=value,
            saved_by_name=saved_by_name,
        )

        project_details_conflict.additional_properties = d
        return project_details_conflict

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
