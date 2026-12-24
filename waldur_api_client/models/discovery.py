from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.component_suggestion import ComponentSuggestion
    from ..models.container_resource import ContainerResource
    from ..models.held_resource import HeldResource


T = TypeVar("T", bound="Discovery")


@_attrs_define
class Discovery:
    """
    Attributes:
        suggestions (list['ComponentSuggestion']):
        held (list['HeldResource']):
        containers (list['ContainerResource']): Resources that hold components rather than being one, such as OpenStack
            tenants and Rancher clusters, which no infosystem holds. They are not suggested; one can still be bound by hand.
    """

    suggestions: list["ComponentSuggestion"]
    held: list["HeldResource"]
    containers: list["ContainerResource"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        suggestions = []
        for suggestions_item_data in self.suggestions:
            suggestions_item = suggestions_item_data.to_dict()
            suggestions.append(suggestions_item)

        held = []
        for held_item_data in self.held:
            held_item = held_item_data.to_dict()
            held.append(held_item)

        containers = []
        for containers_item_data in self.containers:
            containers_item = containers_item_data.to_dict()
            containers.append(containers_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "suggestions": suggestions,
                "held": held,
                "containers": containers,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.component_suggestion import ComponentSuggestion
        from ..models.container_resource import ContainerResource
        from ..models.held_resource import HeldResource

        d = dict(src_dict)
        suggestions = []
        _suggestions = d.pop("suggestions")
        for suggestions_item_data in _suggestions:
            suggestions_item = ComponentSuggestion.from_dict(suggestions_item_data)

            suggestions.append(suggestions_item)

        held = []
        _held = d.pop("held")
        for held_item_data in _held:
            held_item = HeldResource.from_dict(held_item_data)

            held.append(held_item)

        containers = []
        _containers = d.pop("containers")
        for containers_item_data in _containers:
            containers_item = ContainerResource.from_dict(containers_item_data)

            containers.append(containers_item)

        discovery = cls(
            suggestions=suggestions,
            held=held,
            containers=containers,
        )

        discovery.additional_properties = d
        return discovery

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
