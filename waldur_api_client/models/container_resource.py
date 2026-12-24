from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ContainerResource")


@_attrs_define
class ContainerResource:
    """
    Attributes:
        uuid (str):
        name (str):
        state (str):
        project_name (str):
        plan_name (str):
        offering_uuid (str):
        offering_name (str):
        offering_type (str):
    """

    uuid: str
    name: str
    state: str
    project_name: str
    plan_name: str
    offering_uuid: str
    offering_name: str
    offering_type: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        state = self.state

        project_name = self.project_name

        plan_name = self.plan_name

        offering_uuid = self.offering_uuid

        offering_name = self.offering_name

        offering_type = self.offering_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
                "state": state,
                "project_name": project_name,
                "plan_name": plan_name,
                "offering_uuid": offering_uuid,
                "offering_name": offering_name,
                "offering_type": offering_type,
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

        offering_uuid = d.pop("offering_uuid")

        offering_name = d.pop("offering_name")

        offering_type = d.pop("offering_type")

        container_resource = cls(
            uuid=uuid,
            name=name,
            state=state,
            project_name=project_name,
            plan_name=plan_name,
            offering_uuid=offering_uuid,
            offering_name=offering_name,
            offering_type=offering_type,
        )

        container_resource.additional_properties = d
        return container_resource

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
