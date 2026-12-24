from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.infosystem_environment_ref import InfosystemEnvironmentRef


T = TypeVar("T", bound="EstimateShared")


@_attrs_define
class EstimateShared:
    """
    Attributes:
        component_uuid (str):
        component_name (str):
        used_by_count (int): How many other infosystems refer to the component.
        used_by (list['InfosystemEnvironmentRef']): Those of them the caller may see.
    """

    component_uuid: str
    component_name: str
    used_by_count: int
    used_by: list["InfosystemEnvironmentRef"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        component_uuid = self.component_uuid

        component_name = self.component_name

        used_by_count = self.used_by_count

        used_by = []
        for used_by_item_data in self.used_by:
            used_by_item = used_by_item_data.to_dict()
            used_by.append(used_by_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "component_uuid": component_uuid,
                "component_name": component_name,
                "used_by_count": used_by_count,
                "used_by": used_by,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.infosystem_environment_ref import InfosystemEnvironmentRef

        d = dict(src_dict)
        component_uuid = d.pop("component_uuid")

        component_name = d.pop("component_name")

        used_by_count = d.pop("used_by_count")

        used_by = []
        _used_by = d.pop("used_by")
        for used_by_item_data in _used_by:
            used_by_item = InfosystemEnvironmentRef.from_dict(used_by_item_data)

            used_by.append(used_by_item)

        estimate_shared = cls(
            component_uuid=component_uuid,
            component_name=component_name,
            used_by_count=used_by_count,
            used_by=used_by,
        )

        estimate_shared.additional_properties = d
        return estimate_shared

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
