import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.metric_pack_definition import MetricPackDefinition


T = TypeVar("T", bound="MetricPack")


@_attrs_define
class MetricPack:
    """
    Attributes:
        uuid (UUID):
        key (str): Stable name integrations refer to the pack by.
        name (str):
        definition_details (list['MetricPackDefinition']):
        created (datetime.datetime):
        description (Union[Unset, str]):
        definitions (Union[Unset, list[UUID]]): Global catalog definitions the pack adopts.
    """

    uuid: UUID
    key: str
    name: str
    definition_details: list["MetricPackDefinition"]
    created: datetime.datetime
    description: Union[Unset, str] = UNSET
    definitions: Union[Unset, list[UUID]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = str(self.uuid)

        key = self.key

        name = self.name

        definition_details = []
        for definition_details_item_data in self.definition_details:
            definition_details_item = definition_details_item_data.to_dict()
            definition_details.append(definition_details_item)

        created = self.created.isoformat()

        description = self.description

        definitions: Union[Unset, list[str]] = UNSET
        if not isinstance(self.definitions, Unset):
            definitions = []
            for definitions_item_data in self.definitions:
                definitions_item = str(definitions_item_data)
                definitions.append(definitions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "key": key,
                "name": name,
                "definition_details": definition_details,
                "created": created,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if definitions is not UNSET:
            field_dict["definitions"] = definitions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.metric_pack_definition import MetricPackDefinition

        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        key = d.pop("key")

        name = d.pop("name")

        definition_details = []
        _definition_details = d.pop("definition_details")
        for definition_details_item_data in _definition_details:
            definition_details_item = MetricPackDefinition.from_dict(definition_details_item_data)

            definition_details.append(definition_details_item)

        created = isoparse(d.pop("created"))

        description = d.pop("description", UNSET)

        definitions = []
        _definitions = d.pop("definitions", UNSET)
        for definitions_item_data in _definitions or []:
            definitions_item = UUID(definitions_item_data)

            definitions.append(definitions_item)

        metric_pack = cls(
            uuid=uuid,
            key=key,
            name=name,
            definition_details=definition_details,
            created=created,
            description=description,
            definitions=definitions,
        )

        metric_pack.additional_properties = d
        return metric_pack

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
