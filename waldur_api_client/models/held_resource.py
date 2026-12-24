from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="HeldResource")


@_attrs_define
class HeldResource:
    """
    Attributes:
        uuid (str):
        name (str):
        state (str):
        project_name (str):
        plan_name (str):
        component_name (Union[None, str]):
        environment_name (Union[None, str]):
        environment_uuid (Union[None, str]):
        component_uuid (Union[None, str]):
        can_reference (bool): The holding component is in another infosystem of the organization that the caller may see
            and change: a reference to component_uuid can use it here.
    """

    uuid: str
    name: str
    state: str
    project_name: str
    plan_name: str
    component_name: Union[None, str]
    environment_name: Union[None, str]
    environment_uuid: Union[None, str]
    component_uuid: Union[None, str]
    can_reference: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        state = self.state

        project_name = self.project_name

        plan_name = self.plan_name

        component_name: Union[None, str]
        component_name = self.component_name

        environment_name: Union[None, str]
        environment_name = self.environment_name

        environment_uuid: Union[None, str]
        environment_uuid = self.environment_uuid

        component_uuid: Union[None, str]
        component_uuid = self.component_uuid

        can_reference = self.can_reference

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
                "state": state,
                "project_name": project_name,
                "plan_name": plan_name,
                "component_name": component_name,
                "environment_name": environment_name,
                "environment_uuid": environment_uuid,
                "component_uuid": component_uuid,
                "can_reference": can_reference,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        state = d.pop("state")

        project_name = d.pop("project_name")

        plan_name = d.pop("plan_name")

        def _parse_component_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        component_name = _parse_component_name(d.pop("component_name"))

        def _parse_environment_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        environment_name = _parse_environment_name(d.pop("environment_name"))

        def _parse_environment_uuid(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        environment_uuid = _parse_environment_uuid(d.pop("environment_uuid"))

        def _parse_component_uuid(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        component_uuid = _parse_component_uuid(d.pop("component_uuid"))

        can_reference = d.pop("can_reference")

        held_resource = cls(
            uuid=uuid,
            name=name,
            state=state,
            project_name=project_name,
            plan_name=plan_name,
            component_name=component_name,
            environment_name=environment_name,
            environment_uuid=environment_uuid,
            component_uuid=component_uuid,
            can_reference=can_reference,
        )

        held_resource.additional_properties = d
        return held_resource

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
