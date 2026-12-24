from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.component_role_enum import ComponentRoleEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.draft_component_request_sizing import DraftComponentRequestSizing


T = TypeVar("T", bound="DraftComponentRequest")


@_attrs_define
class DraftComponentRequest:
    """
    Attributes:
        uuid (str): The caller's id for the function, 32 hex digits: choices and exclusions name it.
        name (str):
        category (UUID):
        sizing (DraftComponentRequestSizing): Amounts by category component type, such as vcpu, ram, storage.
        role (Union[Unset, ComponentRoleEnum]):  Default: ComponentRoleEnum.OTHER.
        offering_type (Union[Unset, str]):  Default: ''.
        count (Union[Unset, int]):  Default: 1.
    """

    uuid: str
    name: str
    category: UUID
    sizing: "DraftComponentRequestSizing"
    role: Union[Unset, ComponentRoleEnum] = ComponentRoleEnum.OTHER
    offering_type: Union[Unset, str] = ""
    count: Union[Unset, int] = 1
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        category = str(self.category)

        sizing = self.sizing.to_dict()

        role: Union[Unset, str] = UNSET
        if not isinstance(self.role, Unset):
            role = self.role.value

        offering_type = self.offering_type

        count = self.count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
                "category": category,
                "sizing": sizing,
            }
        )
        if role is not UNSET:
            field_dict["role"] = role
        if offering_type is not UNSET:
            field_dict["offering_type"] = offering_type
        if count is not UNSET:
            field_dict["count"] = count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.draft_component_request_sizing import DraftComponentRequestSizing

        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        category = UUID(d.pop("category"))

        sizing = DraftComponentRequestSizing.from_dict(d.pop("sizing"))

        _role = d.pop("role", UNSET)
        role: Union[Unset, ComponentRoleEnum]
        if isinstance(_role, Unset):
            role = UNSET
        else:
            role = ComponentRoleEnum(_role)

        offering_type = d.pop("offering_type", UNSET)

        count = d.pop("count", UNSET)

        draft_component_request = cls(
            uuid=uuid,
            name=name,
            category=category,
            sizing=sizing,
            role=role,
            offering_type=offering_type,
            count=count,
        )

        draft_component_request.additional_properties = d
        return draft_component_request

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
