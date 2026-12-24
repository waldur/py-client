import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProposalComplianceStatus")


@_attrs_define
class ProposalComplianceStatus:
    """
    Attributes:
        error (Union[Unset, str]):
        has_checklist (Union[Unset, bool]):
        is_completed (Union[Unset, bool]):
        requires_review (Union[Unset, bool]):
        completion_percentage (Union[Unset, int]):
        reviewed_by (Union[None, Unset, str]):
        reviewed_at (Union[None, Unset, datetime.datetime]):
        checklist_name (Union[Unset, str]):
        unanswered_required_count (Union[Unset, int]):
    """

    error: Union[Unset, str] = UNSET
    has_checklist: Union[Unset, bool] = UNSET
    is_completed: Union[Unset, bool] = UNSET
    requires_review: Union[Unset, bool] = UNSET
    completion_percentage: Union[Unset, int] = UNSET
    reviewed_by: Union[None, Unset, str] = UNSET
    reviewed_at: Union[None, Unset, datetime.datetime] = UNSET
    checklist_name: Union[Unset, str] = UNSET
    unanswered_required_count: Union[Unset, int] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        error = self.error

        has_checklist = self.has_checklist

        is_completed = self.is_completed

        requires_review = self.requires_review

        completion_percentage = self.completion_percentage

        reviewed_by: Union[None, Unset, str]
        if isinstance(self.reviewed_by, Unset):
            reviewed_by = UNSET
        else:
            reviewed_by = self.reviewed_by

        reviewed_at: Union[None, Unset, str]
        if isinstance(self.reviewed_at, Unset):
            reviewed_at = UNSET
        elif isinstance(self.reviewed_at, datetime.datetime):
            reviewed_at = self.reviewed_at.isoformat()
        else:
            reviewed_at = self.reviewed_at

        checklist_name = self.checklist_name

        unanswered_required_count = self.unanswered_required_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if error is not UNSET:
            field_dict["error"] = error
        if has_checklist is not UNSET:
            field_dict["has_checklist"] = has_checklist
        if is_completed is not UNSET:
            field_dict["is_completed"] = is_completed
        if requires_review is not UNSET:
            field_dict["requires_review"] = requires_review
        if completion_percentage is not UNSET:
            field_dict["completion_percentage"] = completion_percentage
        if reviewed_by is not UNSET:
            field_dict["reviewed_by"] = reviewed_by
        if reviewed_at is not UNSET:
            field_dict["reviewed_at"] = reviewed_at
        if checklist_name is not UNSET:
            field_dict["checklist_name"] = checklist_name
        if unanswered_required_count is not UNSET:
            field_dict["unanswered_required_count"] = unanswered_required_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        error = d.pop("error", UNSET)

        has_checklist = d.pop("has_checklist", UNSET)

        is_completed = d.pop("is_completed", UNSET)

        requires_review = d.pop("requires_review", UNSET)

        completion_percentage = d.pop("completion_percentage", UNSET)

        def _parse_reviewed_by(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        reviewed_by = _parse_reviewed_by(d.pop("reviewed_by", UNSET))

        def _parse_reviewed_at(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reviewed_at_type_0 = isoparse(data)

                return reviewed_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        reviewed_at = _parse_reviewed_at(d.pop("reviewed_at", UNSET))

        checklist_name = d.pop("checklist_name", UNSET)

        unanswered_required_count = d.pop("unanswered_required_count", UNSET)

        proposal_compliance_status = cls(
            error=error,
            has_checklist=has_checklist,
            is_completed=is_completed,
            requires_review=requires_review,
            completion_percentage=completion_percentage,
            reviewed_by=reviewed_by,
            reviewed_at=reviewed_at,
            checklist_name=checklist_name,
            unanswered_required_count=unanswered_required_count,
        )

        proposal_compliance_status.additional_properties = d
        return proposal_compliance_status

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
