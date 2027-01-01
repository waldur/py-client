from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.expected_project_details_request import ExpectedProjectDetailsRequest
    from ..models.proposal_science_field_request import ProposalScienceFieldRequest


T = TypeVar("T", bound="ProposalUpdateProjectDetailsRequest")


@_attrs_define
class ProposalUpdateProjectDetailsRequest:
    """
    Attributes:
        name (Union[Unset, str]):
        description (Union[Unset, str]):
        project_summary (Union[Unset, str]):
        science_fields (Union[Unset, list['ProposalScienceFieldRequest']]): The proposal's science fields, in order.
            Replaces those it has; left out, they are kept.
        requested_duration_months (Union[None, Unset, int]): The project length, in months: one of the call's
            allowed_duration_months.
        contact_emails (Union[Unset, str]): Comma-separated email addresses copied on every mail to the applicant about
            the proposal, while its call asks for them (field_contact_emails).
        expected (Union[Unset, ExpectedProjectDetailsRequest]):
    """

    name: Union[Unset, str] = UNSET
    description: Union[Unset, str] = UNSET
    project_summary: Union[Unset, str] = UNSET
    science_fields: Union[Unset, list["ProposalScienceFieldRequest"]] = UNSET
    requested_duration_months: Union[None, Unset, int] = UNSET
    contact_emails: Union[Unset, str] = UNSET
    expected: Union[Unset, "ExpectedProjectDetailsRequest"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        project_summary = self.project_summary

        science_fields: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.science_fields, Unset):
            science_fields = []
            for science_fields_item_data in self.science_fields:
                science_fields_item = science_fields_item_data.to_dict()
                science_fields.append(science_fields_item)

        requested_duration_months: Union[None, Unset, int]
        if isinstance(self.requested_duration_months, Unset):
            requested_duration_months = UNSET
        else:
            requested_duration_months = self.requested_duration_months

        contact_emails = self.contact_emails

        expected: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.expected, Unset):
            expected = self.expected.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if project_summary is not UNSET:
            field_dict["project_summary"] = project_summary
        if science_fields is not UNSET:
            field_dict["science_fields"] = science_fields
        if requested_duration_months is not UNSET:
            field_dict["requested_duration_months"] = requested_duration_months
        if contact_emails is not UNSET:
            field_dict["contact_emails"] = contact_emails
        if expected is not UNSET:
            field_dict["expected"] = expected

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.expected_project_details_request import ExpectedProjectDetailsRequest
        from ..models.proposal_science_field_request import ProposalScienceFieldRequest

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        project_summary = d.pop("project_summary", UNSET)

        science_fields = []
        _science_fields = d.pop("science_fields", UNSET)
        for science_fields_item_data in _science_fields or []:
            science_fields_item = ProposalScienceFieldRequest.from_dict(science_fields_item_data)

            science_fields.append(science_fields_item)

        def _parse_requested_duration_months(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        requested_duration_months = _parse_requested_duration_months(d.pop("requested_duration_months", UNSET))

        contact_emails = d.pop("contact_emails", UNSET)

        _expected = d.pop("expected", UNSET)
        expected: Union[Unset, ExpectedProjectDetailsRequest]
        if isinstance(_expected, Unset):
            expected = UNSET
        else:
            expected = ExpectedProjectDetailsRequest.from_dict(_expected)

        proposal_update_project_details_request = cls(
            name=name,
            description=description,
            project_summary=project_summary,
            science_fields=science_fields,
            requested_duration_months=requested_duration_months,
            contact_emails=contact_emails,
            expected=expected,
        )

        proposal_update_project_details_request.additional_properties = d
        return proposal_update_project_details_request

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
