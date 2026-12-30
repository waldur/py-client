from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProposalFieldLabelsRequest")


@_attrs_define
class ProposalFieldLabelsRequest:
    """
    Attributes:
        name (Union[Unset, str]):
        project_summary (Union[Unset, str]):
        description (Union[Unset, str]):
        science_fields (Union[Unset, str]):
        supporting_documentation (Union[Unset, str]):
        contact_emails (Union[Unset, str]):
        panel (Union[Unset, str]):
    """

    name: Union[Unset, str] = UNSET
    project_summary: Union[Unset, str] = UNSET
    description: Union[Unset, str] = UNSET
    science_fields: Union[Unset, str] = UNSET
    supporting_documentation: Union[Unset, str] = UNSET
    contact_emails: Union[Unset, str] = UNSET
    panel: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        project_summary = self.project_summary

        description = self.description

        science_fields = self.science_fields

        supporting_documentation = self.supporting_documentation

        contact_emails = self.contact_emails

        panel = self.panel

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if project_summary is not UNSET:
            field_dict["project_summary"] = project_summary
        if description is not UNSET:
            field_dict["description"] = description
        if science_fields is not UNSET:
            field_dict["science_fields"] = science_fields
        if supporting_documentation is not UNSET:
            field_dict["supporting_documentation"] = supporting_documentation
        if contact_emails is not UNSET:
            field_dict["contact_emails"] = contact_emails
        if panel is not UNSET:
            field_dict["panel"] = panel

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        project_summary = d.pop("project_summary", UNSET)

        description = d.pop("description", UNSET)

        science_fields = d.pop("science_fields", UNSET)

        supporting_documentation = d.pop("supporting_documentation", UNSET)

        contact_emails = d.pop("contact_emails", UNSET)

        panel = d.pop("panel", UNSET)

        proposal_field_labels_request = cls(
            name=name,
            project_summary=project_summary,
            description=description,
            science_fields=science_fields,
            supporting_documentation=supporting_documentation,
            contact_emails=contact_emails,
            panel=panel,
        )

        proposal_field_labels_request.additional_properties = d
        return proposal_field_labels_request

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
