from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BindRequestRequest")


@_attrs_define
class BindRequestRequest:
    """
    Attributes:
        resource (UUID):
        scope_kind (Union[Unset, str]):  Default: ''.
        scope_name (Union[Unset, str]):  Default: ''.
    """

    resource: UUID
    scope_kind: Union[Unset, str] = ""
    scope_name: Union[Unset, str] = ""
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        resource = str(self.resource)

        scope_kind = self.scope_kind

        scope_name = self.scope_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "resource": resource,
            }
        )
        if scope_kind is not UNSET:
            field_dict["scope_kind"] = scope_kind
        if scope_name is not UNSET:
            field_dict["scope_name"] = scope_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        resource = UUID(d.pop("resource"))

        scope_kind = d.pop("scope_kind", UNSET)

        scope_name = d.pop("scope_name", UNSET)

        bind_request_request = cls(
            resource=resource,
            scope_kind=scope_kind,
            scope_name=scope_name,
        )

        bind_request_request.additional_properties = d
        return bind_request_request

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
