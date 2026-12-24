from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.environment_kind_enum import EnvironmentKindEnum
from ..models.infosystem_state_enum import InfosystemStateEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="InfosystemEnvironmentSummary")


@_attrs_define
class InfosystemEnvironmentSummary:
    """
    Attributes:
        uuid (str):
        name (str):
        project_name (Union[None, str]):
        components_count (int):
        kind (Union[Unset, EnvironmentKindEnum]):
        state (Union[Unset, InfosystemStateEnum]):
    """

    uuid: str
    name: str
    project_name: Union[None, str]
    components_count: int
    kind: Union[Unset, EnvironmentKindEnum] = UNSET
    state: Union[Unset, InfosystemStateEnum] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        project_name: Union[None, str]
        project_name = self.project_name

        components_count = self.components_count

        kind: Union[Unset, str] = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        state: Union[Unset, str] = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
                "project_name": project_name,
                "components_count": components_count,
            }
        )
        if kind is not UNSET:
            field_dict["kind"] = kind
        if state is not UNSET:
            field_dict["state"] = state

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        def _parse_project_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        project_name = _parse_project_name(d.pop("project_name"))

        components_count = d.pop("components_count")

        _kind = d.pop("kind", UNSET)
        kind: Union[Unset, EnvironmentKindEnum]
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = EnvironmentKindEnum(_kind)

        _state = d.pop("state", UNSET)
        state: Union[Unset, InfosystemStateEnum]
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = InfosystemStateEnum(_state)

        infosystem_environment_summary = cls(
            uuid=uuid,
            name=name,
            project_name=project_name,
            components_count=components_count,
            kind=kind,
            state=state,
        )

        infosystem_environment_summary.additional_properties = d
        return infosystem_environment_summary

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
