from collections.abc import Mapping
from typing import Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.proposal_field_state_enum import ProposalFieldStateEnum
from ..models.supporting_documentation_types_enum import SupportingDocumentationTypesEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="CallProposalFieldConfigRequest")


@_attrs_define
class CallProposalFieldConfigRequest:
    """
    Attributes:
        field_project_summary (Union[Unset, ProposalFieldStateEnum]):
        field_description (Union[Unset, ProposalFieldStateEnum]):
        field_science_fields (Union[Unset, ProposalFieldStateEnum]):
        field_supporting_documentation (Union[Unset, ProposalFieldStateEnum]):
        minimum_supporting_documents (Union[Unset, int]): How many supporting documents a proposal needs before it can
            be submitted, while supporting documentation is required. Ignored when it is optional or hidden.
        supporting_documentation_types (Union[Unset, list[SupportingDocumentationTypesEnum]]): The document formats a
            supporting document may have. Empty accepts every format.
    """

    field_project_summary: Union[Unset, ProposalFieldStateEnum] = UNSET
    field_description: Union[Unset, ProposalFieldStateEnum] = UNSET
    field_science_fields: Union[Unset, ProposalFieldStateEnum] = UNSET
    field_supporting_documentation: Union[Unset, ProposalFieldStateEnum] = UNSET
    minimum_supporting_documents: Union[Unset, int] = UNSET
    supporting_documentation_types: Union[Unset, list[SupportingDocumentationTypesEnum]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_project_summary: Union[Unset, str] = UNSET
        if not isinstance(self.field_project_summary, Unset):
            field_project_summary = self.field_project_summary.value

        field_description: Union[Unset, str] = UNSET
        if not isinstance(self.field_description, Unset):
            field_description = self.field_description.value

        field_science_fields: Union[Unset, str] = UNSET
        if not isinstance(self.field_science_fields, Unset):
            field_science_fields = self.field_science_fields.value

        field_supporting_documentation: Union[Unset, str] = UNSET
        if not isinstance(self.field_supporting_documentation, Unset):
            field_supporting_documentation = self.field_supporting_documentation.value

        minimum_supporting_documents = self.minimum_supporting_documents

        supporting_documentation_types: Union[Unset, list[str]] = UNSET
        if not isinstance(self.supporting_documentation_types, Unset):
            supporting_documentation_types = []
            for supporting_documentation_types_item_data in self.supporting_documentation_types:
                supporting_documentation_types_item = supporting_documentation_types_item_data.value
                supporting_documentation_types.append(supporting_documentation_types_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_project_summary is not UNSET:
            field_dict["field_project_summary"] = field_project_summary
        if field_description is not UNSET:
            field_dict["field_description"] = field_description
        if field_science_fields is not UNSET:
            field_dict["field_science_fields"] = field_science_fields
        if field_supporting_documentation is not UNSET:
            field_dict["field_supporting_documentation"] = field_supporting_documentation
        if minimum_supporting_documents is not UNSET:
            field_dict["minimum_supporting_documents"] = minimum_supporting_documents
        if supporting_documentation_types is not UNSET:
            field_dict["supporting_documentation_types"] = supporting_documentation_types

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _field_project_summary = d.pop("field_project_summary", UNSET)
        field_project_summary: Union[Unset, ProposalFieldStateEnum]
        if isinstance(_field_project_summary, Unset):
            field_project_summary = UNSET
        else:
            field_project_summary = ProposalFieldStateEnum(_field_project_summary)

        _field_description = d.pop("field_description", UNSET)
        field_description: Union[Unset, ProposalFieldStateEnum]
        if isinstance(_field_description, Unset):
            field_description = UNSET
        else:
            field_description = ProposalFieldStateEnum(_field_description)

        _field_science_fields = d.pop("field_science_fields", UNSET)
        field_science_fields: Union[Unset, ProposalFieldStateEnum]
        if isinstance(_field_science_fields, Unset):
            field_science_fields = UNSET
        else:
            field_science_fields = ProposalFieldStateEnum(_field_science_fields)

        _field_supporting_documentation = d.pop("field_supporting_documentation", UNSET)
        field_supporting_documentation: Union[Unset, ProposalFieldStateEnum]
        if isinstance(_field_supporting_documentation, Unset):
            field_supporting_documentation = UNSET
        else:
            field_supporting_documentation = ProposalFieldStateEnum(_field_supporting_documentation)

        minimum_supporting_documents = d.pop("minimum_supporting_documents", UNSET)

        supporting_documentation_types = []
        _supporting_documentation_types = d.pop("supporting_documentation_types", UNSET)
        for supporting_documentation_types_item_data in _supporting_documentation_types or []:
            supporting_documentation_types_item = SupportingDocumentationTypesEnum(
                supporting_documentation_types_item_data
            )

            supporting_documentation_types.append(supporting_documentation_types_item)

        call_proposal_field_config_request = cls(
            field_project_summary=field_project_summary,
            field_description=field_description,
            field_science_fields=field_science_fields,
            field_supporting_documentation=field_supporting_documentation,
            minimum_supporting_documents=minimum_supporting_documents,
            supporting_documentation_types=supporting_documentation_types,
        )

        call_proposal_field_config_request.additional_properties = d
        return call_proposal_field_config_request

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
