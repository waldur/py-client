from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.service_plan import ServicePlan


T = TypeVar("T", bound="ServiceOffering")


@_attrs_define
class ServiceOffering:
    """
    Attributes:
        uuid (str):
        name (str):
        description (str):
        category_uuid (str):
        category_title (str):
        provider_name (str):
        plans (list['ServicePlan']):
    """

    uuid: str
    name: str
    description: str
    category_uuid: str
    category_title: str
    provider_name: str
    plans: list["ServicePlan"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        description = self.description

        category_uuid = self.category_uuid

        category_title = self.category_title

        provider_name = self.provider_name

        plans = []
        for plans_item_data in self.plans:
            plans_item = plans_item_data.to_dict()
            plans.append(plans_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
                "description": description,
                "category_uuid": category_uuid,
                "category_title": category_title,
                "provider_name": provider_name,
                "plans": plans,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.service_plan import ServicePlan

        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        description = d.pop("description")

        category_uuid = d.pop("category_uuid")

        category_title = d.pop("category_title")

        provider_name = d.pop("provider_name")

        plans = []
        _plans = d.pop("plans")
        for plans_item_data in _plans:
            plans_item = ServicePlan.from_dict(plans_item_data)

            plans.append(plans_item)

        service_offering = cls(
            uuid=uuid,
            name=name,
            description=description,
            category_uuid=category_uuid,
            category_title=category_title,
            provider_name=provider_name,
            plans=plans,
        )

        service_offering.additional_properties = d
        return service_offering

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
