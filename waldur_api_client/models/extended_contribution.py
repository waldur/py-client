import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.extended_contribution_status_enum import ExtendedContributionStatusEnum

T = TypeVar("T", bound="ExtendedContribution")


@_attrs_define
class ExtendedContribution:
    """
    Attributes:
        contribution_uuid (str): The contribution named, as hex.
        status (ExtendedContributionStatusEnum):
        detail (str): Why it was refused, when it was.
        proposal_uuid (str): Empty for a contribution not found in the call, or one the caller may not act on: of those
            only the id and the reason are told.
        proposal_name (str):
        step_name (str):
        contributor_name (str): Its contributor, or the offering a per-offering slot assesses.
        previous_due_at (Union[None, datetime.datetime]): When it was due before, once extended.
        due_at (Union[None, datetime.datetime]): When it is due now: the new date once extended.
    """

    contribution_uuid: str
    status: ExtendedContributionStatusEnum
    detail: str
    proposal_uuid: str
    proposal_name: str
    step_name: str
    contributor_name: str
    previous_due_at: Union[None, datetime.datetime]
    due_at: Union[None, datetime.datetime]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        contribution_uuid = self.contribution_uuid

        status = self.status.value

        detail = self.detail

        proposal_uuid = self.proposal_uuid

        proposal_name = self.proposal_name

        step_name = self.step_name

        contributor_name = self.contributor_name

        previous_due_at: Union[None, str]
        if isinstance(self.previous_due_at, datetime.datetime):
            previous_due_at = self.previous_due_at.isoformat()
        else:
            previous_due_at = self.previous_due_at

        due_at: Union[None, str]
        if isinstance(self.due_at, datetime.datetime):
            due_at = self.due_at.isoformat()
        else:
            due_at = self.due_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "contribution_uuid": contribution_uuid,
                "status": status,
                "detail": detail,
                "proposal_uuid": proposal_uuid,
                "proposal_name": proposal_name,
                "step_name": step_name,
                "contributor_name": contributor_name,
                "previous_due_at": previous_due_at,
                "due_at": due_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        contribution_uuid = d.pop("contribution_uuid")

        status = ExtendedContributionStatusEnum(d.pop("status"))

        detail = d.pop("detail")

        proposal_uuid = d.pop("proposal_uuid")

        proposal_name = d.pop("proposal_name")

        step_name = d.pop("step_name")

        contributor_name = d.pop("contributor_name")

        def _parse_previous_due_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_due_at_type_0 = isoparse(data)

                return previous_due_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        previous_due_at = _parse_previous_due_at(d.pop("previous_due_at"))

        def _parse_due_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                due_at_type_0 = isoparse(data)

                return due_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        due_at = _parse_due_at(d.pop("due_at"))

        extended_contribution = cls(
            contribution_uuid=contribution_uuid,
            status=status,
            detail=detail,
            proposal_uuid=proposal_uuid,
            proposal_name=proposal_name,
            step_name=step_name,
            contributor_name=contributor_name,
            previous_due_at=previous_due_at,
            due_at=due_at,
        )

        extended_contribution.additional_properties = d
        return extended_contribution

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
