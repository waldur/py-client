from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.infosystem_template_state_enum import InfosystemTemplateStateEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.template_component_request import TemplateComponentRequest
    from ..models.template_dependency_request import TemplateDependencyRequest


T = TypeVar("T", bound="PatchedInfosystemTemplateRequest")


@_attrs_define
class PatchedInfosystemTemplateRequest:
    """
    Attributes:
        name (Union[Unset, str]):
        description (Union[Unset, str]):
        state (Union[Unset, InfosystemTemplateStateEnum]):
        components (Union[Unset, list['TemplateComponentRequest']]):
        dependencies_input (Union[Unset, list['TemplateDependencyRequest']]):
    """

    name: Union[Unset, str] = UNSET
    description: Union[Unset, str] = UNSET
    state: Union[Unset, InfosystemTemplateStateEnum] = UNSET
    components: Union[Unset, list["TemplateComponentRequest"]] = UNSET
    dependencies_input: Union[Unset, list["TemplateDependencyRequest"]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        state: Union[Unset, str] = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        components: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.components, Unset):
            components = []
            for components_item_data in self.components:
                components_item = components_item_data.to_dict()
                components.append(components_item)

        dependencies_input: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.dependencies_input, Unset):
            dependencies_input = []
            for dependencies_input_item_data in self.dependencies_input:
                dependencies_input_item = dependencies_input_item_data.to_dict()
                dependencies_input.append(dependencies_input_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if state is not UNSET:
            field_dict["state"] = state
        if components is not UNSET:
            field_dict["components"] = components
        if dependencies_input is not UNSET:
            field_dict["dependencies_input"] = dependencies_input

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.template_component_request import TemplateComponentRequest
        from ..models.template_dependency_request import TemplateDependencyRequest

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        _state = d.pop("state", UNSET)
        state: Union[Unset, InfosystemTemplateStateEnum]
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = InfosystemTemplateStateEnum(_state)

        components = []
        _components = d.pop("components", UNSET)
        for components_item_data in _components or []:
            components_item = TemplateComponentRequest.from_dict(components_item_data)

            components.append(components_item)

        dependencies_input = []
        _dependencies_input = d.pop("dependencies_input", UNSET)
        for dependencies_input_item_data in _dependencies_input or []:
            dependencies_input_item = TemplateDependencyRequest.from_dict(dependencies_input_item_data)

            dependencies_input.append(dependencies_input_item)

        patched_infosystem_template_request = cls(
            name=name,
            description=description,
            state=state,
            components=components,
            dependencies_input=dependencies_input,
        )

        patched_infosystem_template_request.additional_properties = d
        return patched_infosystem_template_request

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
