from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.component_suggestion_selector import ComponentSuggestionSelector
    from ..models.discovered_resource import DiscoveredResource


T = TypeVar("T", bound="ComponentSuggestion")


@_attrs_define
class ComponentSuggestion:
    """
    Attributes:
        name (str):
        role (str): A component role, guessed from the offering.
        selector (ComponentSuggestionSelector):
        expected_min (int):
        expected_max (int):
        offering_uuid (str):
        offering_name (str):
        resources (list['DiscoveredResource']):
    """

    name: str
    role: str
    selector: "ComponentSuggestionSelector"
    expected_min: int
    expected_max: int
    offering_uuid: str
    offering_name: str
    resources: list["DiscoveredResource"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        role = self.role

        selector = self.selector.to_dict()

        expected_min = self.expected_min

        expected_max = self.expected_max

        offering_uuid = self.offering_uuid

        offering_name = self.offering_name

        resources = []
        for resources_item_data in self.resources:
            resources_item = resources_item_data.to_dict()
            resources.append(resources_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "role": role,
                "selector": selector,
                "expected_min": expected_min,
                "expected_max": expected_max,
                "offering_uuid": offering_uuid,
                "offering_name": offering_name,
                "resources": resources,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.component_suggestion_selector import ComponentSuggestionSelector
        from ..models.discovered_resource import DiscoveredResource

        d = dict(src_dict)
        name = d.pop("name")

        role = d.pop("role")

        selector = ComponentSuggestionSelector.from_dict(d.pop("selector"))

        expected_min = d.pop("expected_min")

        expected_max = d.pop("expected_max")

        offering_uuid = d.pop("offering_uuid")

        offering_name = d.pop("offering_name")

        resources = []
        _resources = d.pop("resources")
        for resources_item_data in _resources:
            resources_item = DiscoveredResource.from_dict(resources_item_data)

            resources.append(resources_item)

        component_suggestion = cls(
            name=name,
            role=role,
            selector=selector,
            expected_min=expected_min,
            expected_max=expected_max,
            offering_uuid=offering_uuid,
            offering_name=offering_name,
            resources=resources,
        )

        component_suggestion.additional_properties = d
        return component_suggestion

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
