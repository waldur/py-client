from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.environment_kind_enum import EnvironmentKindEnum
from ..models.infosystem_state_enum import InfosystemStateEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="PatchedInfosystemEnvironmentRequest")


@_attrs_define
class PatchedInfosystemEnvironmentRequest:
    """
    Attributes:
        name (Union[Unset, str]):
        description (Union[Unset, str]):
        kind (Union[Unset, EnvironmentKindEnum]):
        project (Union[None, UUID, Unset]):
        state (Union[Unset, InfosystemStateEnum]):
        availability_target (Union[None, Unset, str]): The availability the service should reach, in percent. The
            analysis says whether the calculated one meets it.
    """

    name: Union[Unset, str] = UNSET
    description: Union[Unset, str] = UNSET
    kind: Union[Unset, EnvironmentKindEnum] = UNSET
    project: Union[None, UUID, Unset] = UNSET
    state: Union[Unset, InfosystemStateEnum] = UNSET
    availability_target: Union[None, Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        kind: Union[Unset, str] = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        project: Union[None, Unset, str]
        if isinstance(self.project, Unset):
            project = UNSET
        elif isinstance(self.project, UUID):
            project = str(self.project)
        else:
            project = self.project

        state: Union[Unset, str] = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        availability_target: Union[None, Unset, str]
        if isinstance(self.availability_target, Unset):
            availability_target = UNSET
        else:
            availability_target = self.availability_target

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if kind is not UNSET:
            field_dict["kind"] = kind
        if project is not UNSET:
            field_dict["project"] = project
        if state is not UNSET:
            field_dict["state"] = state
        if availability_target is not UNSET:
            field_dict["availability_target"] = availability_target

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: Union[Unset, EnvironmentKindEnum]
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = EnvironmentKindEnum(_kind)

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

        _state = d.pop("state", UNSET)
        state: Union[Unset, InfosystemStateEnum]
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = InfosystemStateEnum(_state)

        def _parse_availability_target(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        availability_target = _parse_availability_target(d.pop("availability_target", UNSET))

        patched_infosystem_environment_request = cls(
            name=name,
            description=description,
            kind=kind,
            project=project,
            state=state,
            availability_target=availability_target,
        )

        patched_infosystem_environment_request.additional_properties = d
        return patched_infosystem_environment_request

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
