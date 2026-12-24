import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.infosystem_template_state_enum import InfosystemTemplateStateEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.infosystem_template_category_components import InfosystemTemplateCategoryComponents
    from ..models.template_component import TemplateComponent
    from ..models.template_dependency import TemplateDependency


T = TypeVar("T", bound="InfosystemTemplate")


@_attrs_define
class InfosystemTemplate:
    """
    Attributes:
        url (str):
        uuid (UUID):
        name (str):
        version (int):
        dependencies (list['TemplateDependency']):
        category_components (InfosystemTemplateCategoryComponents): The components each category of the template is
            sized in.
        created (datetime.datetime):
        modified (datetime.datetime):
        description (Union[Unset, str]):
        state (Union[Unset, InfosystemTemplateStateEnum]):
        components (Union[Unset, list['TemplateComponent']]):
    """

    url: str
    uuid: UUID
    name: str
    version: int
    dependencies: list["TemplateDependency"]
    category_components: "InfosystemTemplateCategoryComponents"
    created: datetime.datetime
    modified: datetime.datetime
    description: Union[Unset, str] = UNSET
    state: Union[Unset, InfosystemTemplateStateEnum] = UNSET
    components: Union[Unset, list["TemplateComponent"]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        uuid = str(self.uuid)

        name = self.name

        version = self.version

        dependencies = []
        for dependencies_item_data in self.dependencies:
            dependencies_item = dependencies_item_data.to_dict()
            dependencies.append(dependencies_item)

        category_components = self.category_components.to_dict()

        created = self.created.isoformat()

        modified = self.modified.isoformat()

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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "url": url,
                "uuid": uuid,
                "name": name,
                "version": version,
                "dependencies": dependencies,
                "category_components": category_components,
                "created": created,
                "modified": modified,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if state is not UNSET:
            field_dict["state"] = state
        if components is not UNSET:
            field_dict["components"] = components

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.infosystem_template_category_components import InfosystemTemplateCategoryComponents
        from ..models.template_component import TemplateComponent
        from ..models.template_dependency import TemplateDependency

        d = dict(src_dict)
        url = d.pop("url")

        uuid = UUID(d.pop("uuid"))

        name = d.pop("name")

        version = d.pop("version")

        dependencies = []
        _dependencies = d.pop("dependencies")
        for dependencies_item_data in _dependencies:
            dependencies_item = TemplateDependency.from_dict(dependencies_item_data)

            dependencies.append(dependencies_item)

        category_components = InfosystemTemplateCategoryComponents.from_dict(d.pop("category_components"))

        created = isoparse(d.pop("created"))

        modified = isoparse(d.pop("modified"))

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
            components_item = TemplateComponent.from_dict(components_item_data)

            components.append(components_item)

        infosystem_template = cls(
            url=url,
            uuid=uuid,
            name=name,
            version=version,
            dependencies=dependencies,
            category_components=category_components,
            created=created,
            modified=modified,
            description=description,
            state=state,
            components=components,
        )

        infosystem_template.additional_properties = d
        return infosystem_template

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
