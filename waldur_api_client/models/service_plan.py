from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.service_component import ServiceComponent


T = TypeVar("T", bound="ServicePlan")


@_attrs_define
class ServicePlan:
    """
    Attributes:
        uuid (str):
        name (str):
        unit (str):
        components (list['ServiceComponent']):
    """

    uuid: str
    name: str
    unit: str
    components: list["ServiceComponent"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        unit = self.unit

        components = []
        for components_item_data in self.components:
            components_item = components_item_data.to_dict()
            components.append(components_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
                "unit": unit,
                "components": components,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.service_component import ServiceComponent

        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        unit = d.pop("unit")

        components = []
        _components = d.pop("components")
        for components_item_data in _components:
            components_item = ServiceComponent.from_dict(components_item_data)

            components.append(components_item)

        service_plan = cls(
            uuid=uuid,
            name=name,
            unit=unit,
            components=components,
        )

        service_plan.additional_properties = d
        return service_plan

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
