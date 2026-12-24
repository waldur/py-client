from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.component_role_enum import ComponentRoleEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.template_component_sizing import TemplateComponentSizing


T = TypeVar("T", bound="TemplateComponent")


@_attrs_define
class TemplateComponent:
    """
    Attributes:
        uuid (str):
        name (str):
        category_title (Union[None, str]):
        description (Union[Unset, str]):
        role (Union[Unset, ComponentRoleEnum]):
        category (Union[None, UUID, Unset]):
        offering_type (Union[Unset, str]):
        sizing (Union[Unset, TemplateComponentSizing]): Amounts by category component type, in its unit.
        count (Union[Unset, int]):
        required_count (Union[Unset, int]):
        critical (Union[Unset, bool]):
        entry_point (Union[None, Unset, bool]):
    """

    uuid: str
    name: str
    category_title: Union[None, str]
    description: Union[Unset, str] = UNSET
    role: Union[Unset, ComponentRoleEnum] = UNSET
    category: Union[None, UUID, Unset] = UNSET
    offering_type: Union[Unset, str] = UNSET
    sizing: Union[Unset, "TemplateComponentSizing"] = UNSET
    count: Union[Unset, int] = UNSET
    required_count: Union[Unset, int] = UNSET
    critical: Union[Unset, bool] = UNSET
    entry_point: Union[None, Unset, bool] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        category_title: Union[None, str]
        category_title = self.category_title

        description = self.description

        role: Union[Unset, str] = UNSET
        if not isinstance(self.role, Unset):
            role = self.role.value

        category: Union[None, Unset, str]
        if isinstance(self.category, Unset):
            category = UNSET
        elif isinstance(self.category, UUID):
            category = str(self.category)
        else:
            category = self.category

        offering_type = self.offering_type

        sizing: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.sizing, Unset):
            sizing = self.sizing.to_dict()

        count = self.count

        required_count = self.required_count

        critical = self.critical

        entry_point: Union[None, Unset, bool]
        if isinstance(self.entry_point, Unset):
            entry_point = UNSET
        else:
            entry_point = self.entry_point

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
                "category_title": category_title,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if role is not UNSET:
            field_dict["role"] = role
        if category is not UNSET:
            field_dict["category"] = category
        if offering_type is not UNSET:
            field_dict["offering_type"] = offering_type
        if sizing is not UNSET:
            field_dict["sizing"] = sizing
        if count is not UNSET:
            field_dict["count"] = count
        if required_count is not UNSET:
            field_dict["required_count"] = required_count
        if critical is not UNSET:
            field_dict["critical"] = critical
        if entry_point is not UNSET:
            field_dict["entry_point"] = entry_point

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.template_component_sizing import TemplateComponentSizing

        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        def _parse_category_title(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        category_title = _parse_category_title(d.pop("category_title"))

        description = d.pop("description", UNSET)

        _role = d.pop("role", UNSET)
        role: Union[Unset, ComponentRoleEnum]
        if isinstance(_role, Unset):
            role = UNSET
        else:
            role = ComponentRoleEnum(_role)

        def _parse_category(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                category_type_0 = UUID(data)

                return category_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        category = _parse_category(d.pop("category", UNSET))

        offering_type = d.pop("offering_type", UNSET)

        _sizing = d.pop("sizing", UNSET)
        sizing: Union[Unset, TemplateComponentSizing]
        if isinstance(_sizing, Unset):
            sizing = UNSET
        else:
            sizing = TemplateComponentSizing.from_dict(_sizing)

        count = d.pop("count", UNSET)

        required_count = d.pop("required_count", UNSET)

        critical = d.pop("critical", UNSET)

        def _parse_entry_point(data: object) -> Union[None, Unset, bool]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, bool], data)

        entry_point = _parse_entry_point(d.pop("entry_point", UNSET))

        template_component = cls(
            uuid=uuid,
            name=name,
            category_title=category_title,
            description=description,
            role=role,
            category=category,
            offering_type=offering_type,
            sizing=sizing,
            count=count,
            required_count=required_count,
            critical=critical,
            entry_point=entry_point,
        )

        template_component.additional_properties = d
        return template_component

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
