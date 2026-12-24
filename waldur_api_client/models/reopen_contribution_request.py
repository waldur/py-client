import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReopenContributionRequest")


@_attrs_define
class ReopenContributionRequest:
    """
    Attributes:
        message (str): What is to change, for the contributor. Never shown to the applicant.
        contribution_uuid (Union[Unset, UUID]): The contribution to reopen.
        review_uuid (Union[Unset, UUID]): The review to reopen, in place of its contribution_uuid.
        due_at (Union[None, Unset, datetime.datetime]): When the revised contribution is due, in the future. By default
            with its step while that is active, else, and for a review, after the step's duration, counted from now.
    """

    message: str
    contribution_uuid: Union[Unset, UUID] = UNSET
    review_uuid: Union[Unset, UUID] = UNSET
    due_at: Union[None, Unset, datetime.datetime] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        message = self.message

        contribution_uuid: Union[Unset, str] = UNSET
        if not isinstance(self.contribution_uuid, Unset):
            contribution_uuid = str(self.contribution_uuid)

        review_uuid: Union[Unset, str] = UNSET
        if not isinstance(self.review_uuid, Unset):
            review_uuid = str(self.review_uuid)

        due_at: Union[None, Unset, str]
        if isinstance(self.due_at, Unset):
            due_at = UNSET
        elif isinstance(self.due_at, datetime.datetime):
            due_at = self.due_at.isoformat()
        else:
            due_at = self.due_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "message": message,
            }
        )
        if contribution_uuid is not UNSET:
            field_dict["contribution_uuid"] = contribution_uuid
        if review_uuid is not UNSET:
            field_dict["review_uuid"] = review_uuid
        if due_at is not UNSET:
            field_dict["due_at"] = due_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        message = d.pop("message")

        _contribution_uuid = d.pop("contribution_uuid", UNSET)
        contribution_uuid: Union[Unset, UUID]
        if isinstance(_contribution_uuid, Unset):
            contribution_uuid = UNSET
        else:
            contribution_uuid = UUID(_contribution_uuid)

        _review_uuid = d.pop("review_uuid", UNSET)
        review_uuid: Union[Unset, UUID]
        if isinstance(_review_uuid, Unset):
            review_uuid = UNSET
        else:
            review_uuid = UUID(_review_uuid)

        def _parse_due_at(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                due_at_type_0 = isoparse(data)

                return due_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        due_at = _parse_due_at(d.pop("due_at", UNSET))

        reopen_contribution_request = cls(
            message=message,
            contribution_uuid=contribution_uuid,
            review_uuid=review_uuid,
            due_at=due_at,
        )

        reopen_contribution_request.additional_properties = d
        return reopen_contribution_request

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
