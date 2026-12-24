from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.workflow_entity_change import WorkflowEntityChange
    from ..models.workflow_field_change import WorkflowFieldChange


T = TypeVar("T", bound="ApplyCallTemplateResponse")


@_attrs_define
class ApplyCallTemplateResponse:
    """
    Attributes:
        template_uuid (UUID):
        template_name (str):
        template_version (int):
        evaluation_start_changed (bool): Whether the call now starts evaluation at the cut-off instead.
        settings (list['WorkflowFieldChange']): The call's own settings that differ from the template's, which stayed as
            they were: old is the template's value, new the call's.
        panels (list['WorkflowEntityChange']): The domain panels that differ from the template's, which stayed as they
            were: removed is one only the template has.
        warnings (list[str]):
    """

    template_uuid: UUID
    template_name: str
    template_version: int
    evaluation_start_changed: bool
    settings: list["WorkflowFieldChange"]
    panels: list["WorkflowEntityChange"]
    warnings: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        template_uuid = str(self.template_uuid)

        template_name = self.template_name

        template_version = self.template_version

        evaluation_start_changed = self.evaluation_start_changed

        settings = []
        for settings_item_data in self.settings:
            settings_item = settings_item_data.to_dict()
            settings.append(settings_item)

        panels = []
        for panels_item_data in self.panels:
            panels_item = panels_item_data.to_dict()
            panels.append(panels_item)

        warnings = self.warnings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "template_uuid": template_uuid,
                "template_name": template_name,
                "template_version": template_version,
                "evaluation_start_changed": evaluation_start_changed,
                "settings": settings,
                "panels": panels,
                "warnings": warnings,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.workflow_entity_change import WorkflowEntityChange
        from ..models.workflow_field_change import WorkflowFieldChange

        d = dict(src_dict)
        template_uuid = UUID(d.pop("template_uuid"))

        template_name = d.pop("template_name")

        template_version = d.pop("template_version")

        evaluation_start_changed = d.pop("evaluation_start_changed")

        settings = []
        _settings = d.pop("settings")
        for settings_item_data in _settings:
            settings_item = WorkflowFieldChange.from_dict(settings_item_data)

            settings.append(settings_item)

        panels = []
        _panels = d.pop("panels")
        for panels_item_data in _panels:
            panels_item = WorkflowEntityChange.from_dict(panels_item_data)

            panels.append(panels_item)

        warnings = cast(list[str], d.pop("warnings"))

        apply_call_template_response = cls(
            template_uuid=template_uuid,
            template_name=template_name,
            template_version=template_version,
            evaluation_start_changed=evaluation_start_changed,
            settings=settings,
            panels=panels,
            warnings=warnings,
        )

        apply_call_template_response.additional_properties = d
        return apply_call_template_response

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
