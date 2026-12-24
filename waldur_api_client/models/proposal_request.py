from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.blank_enum import BlankEnum
from ..models.oecd_fos_2007_code_enum import OecdFos2007CodeEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.proposal_science_field_request import ProposalScienceFieldRequest


T = TypeVar("T", bound="ProposalRequest")


@_attrs_define
class ProposalRequest:
    """
    Attributes:
        name (str):
        round_uuid (UUID):
        description (Union[Unset, str]):
        project_summary (Union[Unset, str]):
        contact_emails (Union[Unset, str]): Comma-separated email addresses copied on every mail to the applicant about
            the proposal, while its call asks for them (field_contact_emails).
        oecd_fos_2007_code (Union[BlankEnum, None, OecdFos2007CodeEnum, Unset]):
        science_fields (Union[Unset, list['ProposalScienceFieldRequest']]): The research fields the proposal names, each
            a science sub-domain with a share, in the applicant's order.
    """

    name: str
    round_uuid: UUID
    description: Union[Unset, str] = UNSET
    project_summary: Union[Unset, str] = UNSET
    contact_emails: Union[Unset, str] = UNSET
    oecd_fos_2007_code: Union[BlankEnum, None, OecdFos2007CodeEnum, Unset] = UNSET
    science_fields: Union[Unset, list["ProposalScienceFieldRequest"]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        round_uuid = str(self.round_uuid)

        description = self.description

        project_summary = self.project_summary

        contact_emails = self.contact_emails

        oecd_fos_2007_code: Union[None, Unset, str]
        if isinstance(self.oecd_fos_2007_code, Unset):
            oecd_fos_2007_code = UNSET
        elif isinstance(self.oecd_fos_2007_code, OecdFos2007CodeEnum):
            oecd_fos_2007_code = self.oecd_fos_2007_code.value
        elif isinstance(self.oecd_fos_2007_code, BlankEnum):
            oecd_fos_2007_code = self.oecd_fos_2007_code.value
        else:
            oecd_fos_2007_code = self.oecd_fos_2007_code

        science_fields: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.science_fields, Unset):
            science_fields = []
            for science_fields_item_data in self.science_fields:
                science_fields_item = science_fields_item_data.to_dict()
                science_fields.append(science_fields_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "round_uuid": round_uuid,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if project_summary is not UNSET:
            field_dict["project_summary"] = project_summary
        if contact_emails is not UNSET:
            field_dict["contact_emails"] = contact_emails
        if oecd_fos_2007_code is not UNSET:
            field_dict["oecd_fos_2007_code"] = oecd_fos_2007_code
        if science_fields is not UNSET:
            field_dict["science_fields"] = science_fields

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.proposal_science_field_request import ProposalScienceFieldRequest

        d = dict(src_dict)
        name = d.pop("name")

        round_uuid = UUID(d.pop("round_uuid"))

        description = d.pop("description", UNSET)

        project_summary = d.pop("project_summary", UNSET)

        contact_emails = d.pop("contact_emails", UNSET)

        def _parse_oecd_fos_2007_code(data: object) -> Union[BlankEnum, None, OecdFos2007CodeEnum, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                oecd_fos_2007_code_type_0 = OecdFos2007CodeEnum(data)

                return oecd_fos_2007_code_type_0
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                oecd_fos_2007_code_type_1 = BlankEnum(data)

                return oecd_fos_2007_code_type_1
            except:  # noqa: E722
                pass
            return cast(Union[BlankEnum, None, OecdFos2007CodeEnum, Unset], data)

        oecd_fos_2007_code = _parse_oecd_fos_2007_code(d.pop("oecd_fos_2007_code", UNSET))

        science_fields = []
        _science_fields = d.pop("science_fields", UNSET)
        for science_fields_item_data in _science_fields or []:
            science_fields_item = ProposalScienceFieldRequest.from_dict(science_fields_item_data)

            science_fields.append(science_fields_item)

        proposal_request = cls(
            name=name,
            round_uuid=round_uuid,
            description=description,
            project_summary=project_summary,
            contact_emails=contact_emails,
            oecd_fos_2007_code=oecd_fos_2007_code,
            science_fields=science_fields,
        )

        proposal_request.additional_properties = d
        return proposal_request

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
