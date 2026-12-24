from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PatchedOfferingTemplateRequestDocument")


@_attrs_define
class PatchedOfferingTemplateRequestDocument:
    """Offering document in the export_offering format, as a mapping or a YAML string, with agent_configuration and
    parameters. It may not hold secret_options, organization groups, screenshots, files, a customer, resources or
    people. Non-staff see only the offering's name, description and type, its components, plans and parameters.

    """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        patched_offering_template_request_document = cls()

        patched_offering_template_request_document.additional_properties = d
        return patched_offering_template_request_document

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
