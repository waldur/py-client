import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.component_kind_enum import ComponentKindEnum
from ..models.component_role_enum import ComponentRoleEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.component_declared_type_0 import ComponentDeclaredType0
    from ..models.component_planned_limits import ComponentPlannedLimits
    from ..models.component_selector_type_0 import ComponentSelectorType0
    from ..models.infosystem_environment_ref import InfosystemEnvironmentRef


T = TypeVar("T", bound="Component")


@_attrs_define
class Component:
    """
    Attributes:
        url (str):
        uuid (UUID):
        environment (UUID):
        environment_name (str):
        name (str):
        category_title (Union[None, str]):
        referenced_component_name (Union[None, str]):
        referenced_environment_uuid (Union[None, str]):
        referenced_environment_name (Union[None, str]): Null when the caller may not see the infosystem that owns the
            referenced component, as is its uuid and the component's name.
        broken (bool): A reference whose component was deleted.
        referenced_by (list['InfosystemEnvironmentRef']): Other infosystems with a reference to the component, which
            deleting it leaves broken. Only those the caller may see are named; referenced_by_hidden_count counts the rest.
        referenced_by_hidden_count (int):
        live_bindings_count (Union[None, int]):
        details_hidden (bool): True when the component connects to resources outside the caller's projects, or its
            selector can reach other projects. Only uuid, name, kind, role and the infosystem are given then; description,
            selector, expected_min, expected_max, intended_plan, declared and live_bindings_count are null. Always false for
            staff, support and holders of a role on the organization.
        created (datetime.datetime):
        modified (datetime.datetime):
        description (Union[None, Unset, str]):
        role (Union[Unset, ComponentRoleEnum]):
        kind (Union[Unset, ComponentKindEnum]):
        selector (Union['ComponentSelectorType0', None, Unset]): How resources are found: {"type": "resource",
            "offering_uuid", "offering_type", "plan_uuid", "project_uuid", "name_glob"} or {"type": "manual"}.
        expected_min (Union[None, Unset, int]):
        expected_max (Union[None, Unset, int]):
        intended_plan (Union[None, UUID, Unset]):
        category (Union[None, UUID, Unset]):
        planned_limits (Union[Unset, ComponentPlannedLimits]): The limits a planned component would be ordered with, by
            offering component type.
        planned_count (Union[Unset, int]): How many resources a planned component would be ordered.
        declared (Union['ComponentDeclaredType0', None, Unset]): Values stated for an external component, such as
            availability, RTO, RPO and jurisdiction.
        required_count (Union[Unset, int]): How many of its resources must be up for it to serve, such as 2 for a
            database of three nodes with a quorum of two.
        critical (Union[Unset, bool]): Whether the service fails without it. One that only degrades the service does not
            count toward its availability.
        entry_point (Union[None, Unset, bool]): Whether users reach the service through it. Empty to derive it: the web
            components, or else those nothing depends on.
        referenced (Union[None, UUID, Unset]): For a reference only, and given when it is created: the component of
            another infosystem of the organization that it uses. Null once that component is deleted.
    """

    url: str
    uuid: UUID
    environment: UUID
    environment_name: str
    name: str
    category_title: Union[None, str]
    referenced_component_name: Union[None, str]
    referenced_environment_uuid: Union[None, str]
    referenced_environment_name: Union[None, str]
    broken: bool
    referenced_by: list["InfosystemEnvironmentRef"]
    referenced_by_hidden_count: int
    live_bindings_count: Union[None, int]
    details_hidden: bool
    created: datetime.datetime
    modified: datetime.datetime
    description: Union[None, Unset, str] = UNSET
    role: Union[Unset, ComponentRoleEnum] = UNSET
    kind: Union[Unset, ComponentKindEnum] = UNSET
    selector: Union["ComponentSelectorType0", None, Unset] = UNSET
    expected_min: Union[None, Unset, int] = UNSET
    expected_max: Union[None, Unset, int] = UNSET
    intended_plan: Union[None, UUID, Unset] = UNSET
    category: Union[None, UUID, Unset] = UNSET
    planned_limits: Union[Unset, "ComponentPlannedLimits"] = UNSET
    planned_count: Union[Unset, int] = UNSET
    declared: Union["ComponentDeclaredType0", None, Unset] = UNSET
    required_count: Union[Unset, int] = UNSET
    critical: Union[Unset, bool] = UNSET
    entry_point: Union[None, Unset, bool] = UNSET
    referenced: Union[None, UUID, Unset] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.component_declared_type_0 import ComponentDeclaredType0
        from ..models.component_selector_type_0 import ComponentSelectorType0

        url = self.url

        uuid = str(self.uuid)

        environment = str(self.environment)

        environment_name = self.environment_name

        name = self.name

        category_title: Union[None, str]
        category_title = self.category_title

        referenced_component_name: Union[None, str]
        referenced_component_name = self.referenced_component_name

        referenced_environment_uuid: Union[None, str]
        referenced_environment_uuid = self.referenced_environment_uuid

        referenced_environment_name: Union[None, str]
        referenced_environment_name = self.referenced_environment_name

        broken = self.broken

        referenced_by = []
        for referenced_by_item_data in self.referenced_by:
            referenced_by_item = referenced_by_item_data.to_dict()
            referenced_by.append(referenced_by_item)

        referenced_by_hidden_count = self.referenced_by_hidden_count

        live_bindings_count: Union[None, int]
        live_bindings_count = self.live_bindings_count

        details_hidden = self.details_hidden

        created = self.created.isoformat()

        modified = self.modified.isoformat()

        description: Union[None, Unset, str]
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        role: Union[Unset, str] = UNSET
        if not isinstance(self.role, Unset):
            role = self.role.value

        kind: Union[Unset, str] = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        selector: Union[None, Unset, dict[str, Any]]
        if isinstance(self.selector, Unset):
            selector = UNSET
        elif isinstance(self.selector, ComponentSelectorType0):
            selector = self.selector.to_dict()
        else:
            selector = self.selector

        expected_min: Union[None, Unset, int]
        if isinstance(self.expected_min, Unset):
            expected_min = UNSET
        else:
            expected_min = self.expected_min

        expected_max: Union[None, Unset, int]
        if isinstance(self.expected_max, Unset):
            expected_max = UNSET
        else:
            expected_max = self.expected_max

        intended_plan: Union[None, Unset, str]
        if isinstance(self.intended_plan, Unset):
            intended_plan = UNSET
        elif isinstance(self.intended_plan, UUID):
            intended_plan = str(self.intended_plan)
        else:
            intended_plan = self.intended_plan

        category: Union[None, Unset, str]
        if isinstance(self.category, Unset):
            category = UNSET
        elif isinstance(self.category, UUID):
            category = str(self.category)
        else:
            category = self.category

        planned_limits: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.planned_limits, Unset):
            planned_limits = self.planned_limits.to_dict()

        planned_count = self.planned_count

        declared: Union[None, Unset, dict[str, Any]]
        if isinstance(self.declared, Unset):
            declared = UNSET
        elif isinstance(self.declared, ComponentDeclaredType0):
            declared = self.declared.to_dict()
        else:
            declared = self.declared

        required_count = self.required_count

        critical = self.critical

        entry_point: Union[None, Unset, bool]
        if isinstance(self.entry_point, Unset):
            entry_point = UNSET
        else:
            entry_point = self.entry_point

        referenced: Union[None, Unset, str]
        if isinstance(self.referenced, Unset):
            referenced = UNSET
        elif isinstance(self.referenced, UUID):
            referenced = str(self.referenced)
        else:
            referenced = self.referenced

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "url": url,
                "uuid": uuid,
                "environment": environment,
                "environment_name": environment_name,
                "name": name,
                "category_title": category_title,
                "referenced_component_name": referenced_component_name,
                "referenced_environment_uuid": referenced_environment_uuid,
                "referenced_environment_name": referenced_environment_name,
                "broken": broken,
                "referenced_by": referenced_by,
                "referenced_by_hidden_count": referenced_by_hidden_count,
                "live_bindings_count": live_bindings_count,
                "details_hidden": details_hidden,
                "created": created,
                "modified": modified,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if role is not UNSET:
            field_dict["role"] = role
        if kind is not UNSET:
            field_dict["kind"] = kind
        if selector is not UNSET:
            field_dict["selector"] = selector
        if expected_min is not UNSET:
            field_dict["expected_min"] = expected_min
        if expected_max is not UNSET:
            field_dict["expected_max"] = expected_max
        if intended_plan is not UNSET:
            field_dict["intended_plan"] = intended_plan
        if category is not UNSET:
            field_dict["category"] = category
        if planned_limits is not UNSET:
            field_dict["planned_limits"] = planned_limits
        if planned_count is not UNSET:
            field_dict["planned_count"] = planned_count
        if declared is not UNSET:
            field_dict["declared"] = declared
        if required_count is not UNSET:
            field_dict["required_count"] = required_count
        if critical is not UNSET:
            field_dict["critical"] = critical
        if entry_point is not UNSET:
            field_dict["entry_point"] = entry_point
        if referenced is not UNSET:
            field_dict["referenced"] = referenced

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.component_declared_type_0 import ComponentDeclaredType0
        from ..models.component_planned_limits import ComponentPlannedLimits
        from ..models.component_selector_type_0 import ComponentSelectorType0
        from ..models.infosystem_environment_ref import InfosystemEnvironmentRef

        d = dict(src_dict)
        url = d.pop("url")

        uuid = UUID(d.pop("uuid"))

        environment = UUID(d.pop("environment"))

        environment_name = d.pop("environment_name")

        name = d.pop("name")

        def _parse_category_title(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        category_title = _parse_category_title(d.pop("category_title"))

        def _parse_referenced_component_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        referenced_component_name = _parse_referenced_component_name(d.pop("referenced_component_name"))

        def _parse_referenced_environment_uuid(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        referenced_environment_uuid = _parse_referenced_environment_uuid(d.pop("referenced_environment_uuid"))

        def _parse_referenced_environment_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        referenced_environment_name = _parse_referenced_environment_name(d.pop("referenced_environment_name"))

        broken = d.pop("broken")

        referenced_by = []
        _referenced_by = d.pop("referenced_by")
        for referenced_by_item_data in _referenced_by:
            referenced_by_item = InfosystemEnvironmentRef.from_dict(referenced_by_item_data)

            referenced_by.append(referenced_by_item)

        referenced_by_hidden_count = d.pop("referenced_by_hidden_count")

        def _parse_live_bindings_count(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        live_bindings_count = _parse_live_bindings_count(d.pop("live_bindings_count"))

        details_hidden = d.pop("details_hidden")

        created = isoparse(d.pop("created"))

        modified = isoparse(d.pop("modified"))

        def _parse_description(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        description = _parse_description(d.pop("description", UNSET))

        _role = d.pop("role", UNSET)
        role: Union[Unset, ComponentRoleEnum]
        if isinstance(_role, Unset):
            role = UNSET
        else:
            role = ComponentRoleEnum(_role)

        _kind = d.pop("kind", UNSET)
        kind: Union[Unset, ComponentKindEnum]
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = ComponentKindEnum(_kind)

        def _parse_selector(data: object) -> Union["ComponentSelectorType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                selector_type_0 = ComponentSelectorType0.from_dict(data)

                return selector_type_0
            except:  # noqa: E722
                pass
            return cast(Union["ComponentSelectorType0", None, Unset], data)

        selector = _parse_selector(d.pop("selector", UNSET))

        def _parse_expected_min(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        expected_min = _parse_expected_min(d.pop("expected_min", UNSET))

        def _parse_expected_max(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        expected_max = _parse_expected_max(d.pop("expected_max", UNSET))

        def _parse_intended_plan(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                intended_plan_type_0 = UUID(data)

                return intended_plan_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        intended_plan = _parse_intended_plan(d.pop("intended_plan", UNSET))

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

        _planned_limits = d.pop("planned_limits", UNSET)
        planned_limits: Union[Unset, ComponentPlannedLimits]
        if isinstance(_planned_limits, Unset):
            planned_limits = UNSET
        else:
            planned_limits = ComponentPlannedLimits.from_dict(_planned_limits)

        planned_count = d.pop("planned_count", UNSET)

        def _parse_declared(data: object) -> Union["ComponentDeclaredType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                declared_type_0 = ComponentDeclaredType0.from_dict(data)

                return declared_type_0
            except:  # noqa: E722
                pass
            return cast(Union["ComponentDeclaredType0", None, Unset], data)

        declared = _parse_declared(d.pop("declared", UNSET))

        required_count = d.pop("required_count", UNSET)

        critical = d.pop("critical", UNSET)

        def _parse_entry_point(data: object) -> Union[None, Unset, bool]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, bool], data)

        entry_point = _parse_entry_point(d.pop("entry_point", UNSET))

        def _parse_referenced(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                referenced_type_0 = UUID(data)

                return referenced_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        referenced = _parse_referenced(d.pop("referenced", UNSET))

        component = cls(
            url=url,
            uuid=uuid,
            environment=environment,
            environment_name=environment_name,
            name=name,
            category_title=category_title,
            referenced_component_name=referenced_component_name,
            referenced_environment_uuid=referenced_environment_uuid,
            referenced_environment_name=referenced_environment_name,
            broken=broken,
            referenced_by=referenced_by,
            referenced_by_hidden_count=referenced_by_hidden_count,
            live_bindings_count=live_bindings_count,
            details_hidden=details_hidden,
            created=created,
            modified=modified,
            description=description,
            role=role,
            kind=kind,
            selector=selector,
            expected_min=expected_min,
            expected_max=expected_max,
            intended_plan=intended_plan,
            category=category,
            planned_limits=planned_limits,
            planned_count=planned_count,
            declared=declared,
            required_count=required_count,
            critical=critical,
            entry_point=entry_point,
            referenced=referenced,
        )

        component.additional_properties = d
        return component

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
