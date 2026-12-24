from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.suggestion_change_limits import SuggestionChangeLimits


T = TypeVar("T", bound="SuggestionChange")


@_attrs_define
class SuggestionChange:
    """
    Attributes:
        action (str): resize, switch, add or remove.
        resource (Union[Unset, str]):
        plan (Union[Unset, str]):
        component (Union[Unset, str]):
        project (Union[Unset, str]):
        limits (Union[Unset, SuggestionChangeLimits]):
        name (Union[Unset, str]):
    """

    action: str
    resource: Union[Unset, str] = UNSET
    plan: Union[Unset, str] = UNSET
    component: Union[Unset, str] = UNSET
    project: Union[Unset, str] = UNSET
    limits: Union[Unset, "SuggestionChangeLimits"] = UNSET
    name: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        action = self.action

        resource = self.resource

        plan = self.plan

        component = self.component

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
        from ..models.suggestion_change_limits import SuggestionChangeLimits

        d = dict(src_dict)
        action = d.pop("action")

        resource = d.pop("resource", UNSET)

        plan = d.pop("plan", UNSET)

        component = d.pop("component", UNSET)

        project = d.pop("project", UNSET)

        _limits = d.pop("limits", UNSET)
        limits: Union[Unset, SuggestionChangeLimits]
        if isinstance(_limits, Unset):
            limits = UNSET
        else:
            limits = SuggestionChangeLimits.from_dict(_limits)

        name = d.pop("name", UNSET)

        suggestion_change = cls(
            action=action,
            resource=resource,
            plan=plan,
            component=component,
            project=project,
            limits=limits,
            name=name,
        )

        suggestion_change.additional_properties = d
        return suggestion_change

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
