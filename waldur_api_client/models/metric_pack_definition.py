from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.metric_definition_state_enum import MetricDefinitionStateEnum
from ..models.metric_kind_enum import MetricKindEnum

if TYPE_CHECKING:
    from ..models.metric_pack_definition_attribute_keys import MetricPackDefinitionAttributeKeys


T = TypeVar("T", bound="MetricPackDefinition")


@_attrs_define
class MetricPackDefinition:
    """
    Attributes:
        uuid (UUID):
        key (str): Name services report against. Cannot be changed.
        name (str):
        unit (str): UCUM unit, for example h, % or {learners}.
        kind (MetricKindEnum):
        attribute_keys (MetricPackDefinitionAttributeKeys): Attribute names a point may carry, for example course.
        state (MetricDefinitionStateEnum):
    """

    uuid: UUID
    key: str
    name: str
    unit: str
    kind: MetricKindEnum
    attribute_keys: "MetricPackDefinitionAttributeKeys"
    state: MetricDefinitionStateEnum
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = str(self.uuid)

        key = self.key

        name = self.name

        unit = self.unit

        kind = self.kind.value

        attribute_keys = self.attribute_keys.to_dict()

        state = self.state.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "key": key,
                "name": name,
                "unit": unit,
                "kind": kind,
                "attribute_keys": attribute_keys,
                "state": state,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.metric_pack_definition_attribute_keys import MetricPackDefinitionAttributeKeys

        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        key = d.pop("key")

        name = d.pop("name")

        unit = d.pop("unit")

        kind = MetricKindEnum(d.pop("kind"))

        attribute_keys = MetricPackDefinitionAttributeKeys.from_dict(d.pop("attribute_keys"))

        state = MetricDefinitionStateEnum(d.pop("state"))

        metric_pack_definition = cls(
            uuid=uuid,
            key=key,
            name=name,
            unit=unit,
            kind=kind,
            attribute_keys=attribute_keys,
            state=state,
        )

        metric_pack_definition.additional_properties = d
        return metric_pack_definition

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
