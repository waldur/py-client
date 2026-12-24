from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.conflict_check_applicant import ConflictCheckApplicant


T = TypeVar("T", bound="ConflictCheck")


@_attrs_define
class ConflictCheck:
    """
    Attributes:
        proposal_name (str):
        project_summary (str):
        applicants (list['ConflictCheckApplicant']): The applicant team, with only the attributes the call shows its
            evaluators.
        requested_offerings (list[str]):
    """

    proposal_name: str
    project_summary: str
    applicants: list["ConflictCheckApplicant"]
    requested_offerings: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        proposal_name = self.proposal_name

        project_summary = self.project_summary

        applicants = []
        for applicants_item_data in self.applicants:
            applicants_item = applicants_item_data.to_dict()
            applicants.append(applicants_item)

        requested_offerings = self.requested_offerings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "proposal_name": proposal_name,
                "project_summary": project_summary,
                "applicants": applicants,
                "requested_offerings": requested_offerings,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.conflict_check_applicant import ConflictCheckApplicant

        d = dict(src_dict)
        proposal_name = d.pop("proposal_name")

        project_summary = d.pop("project_summary")

        applicants = []
        _applicants = d.pop("applicants")
        for applicants_item_data in _applicants:
            applicants_item = ConflictCheckApplicant.from_dict(applicants_item_data)

            applicants.append(applicants_item)

        requested_offerings = cast(list[str], d.pop("requested_offerings"))

        conflict_check = cls(
            proposal_name=proposal_name,
            project_summary=project_summary,
            applicants=applicants,
            requested_offerings=requested_offerings,
        )

        conflict_check.additional_properties = d
        return conflict_check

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
