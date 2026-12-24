from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.codes_enum import CodesEnum

T = TypeVar("T", bound="ResourceWarning_")


@_attrs_define
class ResourceWarning_:
    """
    Attributes:
        resource_uuid (UUID):
        resource_name (str):
        project_uuid (UUID):
        project_name (str):
        codes (list[CodesEnum]): no_backend_id: the site agent leaves the resource out of membership sync.
            member_access_restricted: members are given no access. not_synced: the site agent has run membership sync on the
            offering, but not on this resource within the threshold.
    """

    resource_uuid: UUID
    resource_name: str
    project_uuid: UUID
    project_name: str
    codes: list[CodesEnum]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        resource_uuid = str(self.resource_uuid)

        resource_name = self.resource_name

        project_uuid = str(self.project_uuid)

        project_name = self.project_name

        codes = []
        for codes_item_data in self.codes:
            codes_item = codes_item_data.value
            codes.append(codes_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "resource_uuid": resource_uuid,
                "resource_name": resource_name,
                "project_uuid": project_uuid,
                "project_name": project_name,
                "codes": codes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        resource_uuid = UUID(d.pop("resource_uuid"))

        resource_name = d.pop("resource_name")

        project_uuid = UUID(d.pop("project_uuid"))

        project_name = d.pop("project_name")

        codes = []
        _codes = d.pop("codes")
        for codes_item_data in _codes:
            codes_item = CodesEnum(codes_item_data)

            codes.append(codes_item)

        resource_warning = cls(
            resource_uuid=resource_uuid,
            resource_name=resource_name,
            project_uuid=project_uuid,
            project_name=project_name,
            codes=codes,
        )

        resource_warning.additional_properties = d
        return resource_warning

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
