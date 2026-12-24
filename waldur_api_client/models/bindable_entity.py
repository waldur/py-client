from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="BindableEntity")


@_attrs_define
class BindableEntity:
    """
    Attributes:
        type_ (str):
        uuid (UUID):
        name (str):
        context (str): Where the entity belongs, such as its organization.
    """

    type_: str
    uuid: UUID
    name: str
    context: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        uuid = str(self.uuid)

        name = self.name

        context = self.context

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "uuid": uuid,
                "name": name,
                "context": context,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type")

        uuid = UUID(d.pop("uuid"))

        name = d.pop("name")

        context = d.pop("context")

        bindable_entity = cls(
            type_=type_,
            uuid=uuid,
            name=name,
            context=context,
        )

        bindable_entity.additional_properties = d
        return bindable_entity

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
