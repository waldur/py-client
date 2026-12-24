from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.component_kind_enum import ComponentKindEnum
from ..models.component_role_enum import ComponentRoleEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.patched_component_request_declared_type_0 import PatchedComponentRequestDeclaredType0
    from ..models.patched_component_request_planned_limits import PatchedComponentRequestPlannedLimits
    from ..models.patched_component_request_selector_type_0 import PatchedComponentRequestSelectorType0


T = TypeVar("T", bound="PatchedComponentRequest")


@_attrs_define
class PatchedComponentRequest:
    """
    Attributes:
        name (Union[Unset, str]):
        description (Union[None, Unset, str]):
        role (Union[Unset, ComponentRoleEnum]):
        kind (Union[Unset, ComponentKindEnum]):
        selector (Union['PatchedComponentRequestSelectorType0', None, Unset]): How resources are found: {"type":
            "resource", "offering_uuid", "offering_type", "plan_uuid", "project_uuid", "name_glob"} or {"type": "manual"}.
        expected_min (Union[None, Unset, int]):
        expected_max (Union[None, Unset, int]):
        intended_plan (Union[None, UUID, Unset]):
        category (Union[None, UUID, Unset]):
        planned_limits (Union[Unset, PatchedComponentRequestPlannedLimits]): The limits a planned component would be
            ordered with, by offering component type.
        planned_count (Union[Unset, int]): How many resources a planned component would be ordered.
        declared (Union['PatchedComponentRequestDeclaredType0', None, Unset]): Values stated for an external component,
            such as availability, RTO, RPO and jurisdiction.
        required_count (Union[Unset, int]): How many of its resources must be up for it to serve, such as 2 for a
            database of three nodes with a quorum of two.
        critical (Union[Unset, bool]): Whether the service fails without it. One that only degrades the service does not
            count toward its availability.
        entry_point (Union[None, Unset, bool]): Whether users reach the service through it. Empty to derive it: the web
            components, or else those nothing depends on.
    """

    name: Union[Unset, str] = UNSET
    description: Union[None, Unset, str] = UNSET
    role: Union[Unset, ComponentRoleEnum] = UNSET
    kind: Union[Unset, ComponentKindEnum] = UNSET
    selector: Union["PatchedComponentRequestSelectorType0", None, Unset] = UNSET
    expected_min: Union[None, Unset, int] = UNSET
    expected_max: Union[None, Unset, int] = UNSET
    intended_plan: Union[None, UUID, Unset] = UNSET
    category: Union[None, UUID, Unset] = UNSET
    planned_limits: Union[Unset, "PatchedComponentRequestPlannedLimits"] = UNSET
    planned_count: Union[Unset, int] = UNSET
    declared: Union["PatchedComponentRequestDeclaredType0", None, Unset] = UNSET
    required_count: Union[Unset, int] = UNSET
    critical: Union[Unset, bool] = UNSET
    entry_point: Union[None, Unset, bool] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.patched_component_request_declared_type_0 import PatchedComponentRequestDeclaredType0
        from ..models.patched_component_request_selector_type_0 import PatchedComponentRequestSelectorType0

        name = self.name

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
        elif isinstance(self.selector, PatchedComponentRequestSelectorType0):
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
        elif isinstance(self.declared, PatchedComponentRequestDeclaredType0):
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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.patched_component_request_declared_type_0 import PatchedComponentRequestDeclaredType0
        from ..models.patched_component_request_planned_limits import PatchedComponentRequestPlannedLimits
        from ..models.patched_component_request_selector_type_0 import PatchedComponentRequestSelectorType0

        d = dict(src_dict)
        name = d.pop("name", UNSET)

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

        def _parse_selector(data: object) -> Union["PatchedComponentRequestSelectorType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                selector_type_0 = PatchedComponentRequestSelectorType0.from_dict(data)

                return selector_type_0
            except:  # noqa: E722
                pass
            return cast(Union["PatchedComponentRequestSelectorType0", None, Unset], data)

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
        planned_limits: Union[Unset, PatchedComponentRequestPlannedLimits]
        if isinstance(_planned_limits, Unset):
            planned_limits = UNSET
        else:
            planned_limits = PatchedComponentRequestPlannedLimits.from_dict(_planned_limits)

        planned_count = d.pop("planned_count", UNSET)

        def _parse_declared(data: object) -> Union["PatchedComponentRequestDeclaredType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                declared_type_0 = PatchedComponentRequestDeclaredType0.from_dict(data)

                return declared_type_0
            except:  # noqa: E722
                pass
            return cast(Union["PatchedComponentRequestDeclaredType0", None, Unset], data)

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

        patched_component_request = cls(
            name=name,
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
        )

        patched_component_request.additional_properties = d
        return patched_component_request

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
