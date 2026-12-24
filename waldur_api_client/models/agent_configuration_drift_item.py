from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent_configuration_drift_item_change_enum import AgentConfigurationDriftItemChangeEnum
from ..models.section_enum import SectionEnum

T = TypeVar("T", bound="AgentConfigurationDriftItem")


@_attrs_define
class AgentConfigurationDriftItem:
    """
    Attributes:
        section (SectionEnum):
        key (str):
        change (AgentConfigurationDriftItemChangeEnum):
        fields (list[str]): Of a changed component, the fields that changed.
        old_backend (Union[None, str]): Of a role, the backend the agent runs.
        new_backend (Union[None, str]): Of a role, the backend Waldur serves now.
    """

    section: SectionEnum
    key: str
    change: AgentConfigurationDriftItemChangeEnum
    fields: list[str]
    old_backend: Union[None, str]
    new_backend: Union[None, str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        section = self.section.value

        key = self.key

        change = self.change.value

        fields = self.fields

        old_backend: Union[None, str]
        old_backend = self.old_backend

        new_backend: Union[None, str]
        new_backend = self.new_backend

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "section": section,
                "key": key,
                "change": change,
                "fields": fields,
                "old_backend": old_backend,
                "new_backend": new_backend,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        section = SectionEnum(d.pop("section"))

        key = d.pop("key")

        change = AgentConfigurationDriftItemChangeEnum(d.pop("change"))

        fields = cast(list[str], d.pop("fields"))

        def _parse_old_backend(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        old_backend = _parse_old_backend(d.pop("old_backend"))

        def _parse_new_backend(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        new_backend = _parse_new_backend(d.pop("new_backend"))

        agent_configuration_drift_item = cls(
            section=section,
            key=key,
            change=change,
            fields=fields,
            old_backend=old_backend,
            new_backend=new_backend,
        )

        agent_configuration_drift_item.additional_properties = d
        return agent_configuration_drift_item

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
