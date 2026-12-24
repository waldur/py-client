from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.estimate_change_action_enum import EstimateChangeActionEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.estimate_change_request_limits import EstimateChangeRequestLimits


T = TypeVar("T", bound="EstimateChangeRequest")


@_attrs_define
class EstimateChangeRequest:
    """
    Attributes:
        action (EstimateChangeActionEnum):
        resource (Union[None, UUID, Unset]):
        plan (Union[None, UUID, Unset]):
        component (Union[None, UUID, Unset]):
        project (Union[None, UUID, Unset]):
        limits (Union[Unset, EstimateChangeRequestLimits]):
        name (Union[Unset, str]):
    """

    action: EstimateChangeActionEnum
    resource: Union[None, UUID, Unset] = UNSET
    plan: Union[None, UUID, Unset] = UNSET
    component: Union[None, UUID, Unset] = UNSET
    project: Union[None, UUID, Unset] = UNSET
    limits: Union[Unset, "EstimateChangeRequestLimits"] = UNSET
    name: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        action = self.action.value

        resource: Union[None, Unset, str]
        if isinstance(self.resource, Unset):
            resource = UNSET
        elif isinstance(self.resource, UUID):
            resource = str(self.resource)
        else:
            resource = self.resource

        plan: Union[None, Unset, str]
        if isinstance(self.plan, Unset):
            plan = UNSET
        elif isinstance(self.plan, UUID):
            plan = str(self.plan)
        else:
            plan = self.plan

        component: Union[None, Unset, str]
        if isinstance(self.component, Unset):
            component = UNSET
        elif isinstance(self.component, UUID):
            component = str(self.component)
        else:
            component = self.component

        project: Union[None, Unset, str]
        if isinstance(self.project, Unset):
            project = UNSET
        elif isinstance(self.project, UUID):
            project = str(self.project)
        else:
            project = self.project

        limits: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.limits, Unset):
            limits = self.limits.to_dict()

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "action": action,
            }
        )
        if resource is not UNSET:
            field_dict["resource"] = resource
        if plan is not UNSET:
            field_dict["plan"] = plan
        if component is not UNSET:
            field_dict["component"] = component
        if project is not UNSET:
            field_dict["project"] = project
        if limits is not UNSET:
            field_dict["limits"] = limits
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.estimate_change_request_limits import EstimateChangeRequestLimits

        d = dict(src_dict)
        action = EstimateChangeActionEnum(d.pop("action"))

        def _parse_resource(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resource_type_0 = UUID(data)

                return resource_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        resource = _parse_resource(d.pop("resource", UNSET))

        def _parse_plan(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                plan_type_0 = UUID(data)

                return plan_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        plan = _parse_plan(d.pop("plan", UNSET))

        def _parse_component(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                component_type_0 = UUID(data)

                return component_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        component = _parse_component(d.pop("component", UNSET))

        def _parse_project(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                project_type_0 = UUID(data)

                return project_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        project = _parse_project(d.pop("project", UNSET))

        _limits = d.pop("limits", UNSET)
        limits: Union[Unset, EstimateChangeRequestLimits]
        if isinstance(_limits, Unset):
            limits = UNSET
        else:
            limits = EstimateChangeRequestLimits.from_dict(_limits)

        name = d.pop("name", UNSET)

        estimate_change_request = cls(
            action=action,
            resource=resource,
            plan=plan,
            component=component,
            project=project,
            limits=limits,
            name=name,
        )

        estimate_change_request.additional_properties = d
        return estimate_change_request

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
