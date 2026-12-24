import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="StepContributionReopening")


@_attrs_define
class StepContributionReopening:
    """
    Attributes:
        change_request_uuid (Union[Unset, UUID]):
        message (Union[Unset, str]): What is to change.
        reopened_at (Union[Unset, datetime.datetime]):
        reopened_by_name (Union[None, Unset, str]): Who reopened it. Null for whoever reads it only as an input of their
            own step.
        due_at (Union[None, Unset, datetime.datetime]):
        is_being_revised (Union[Unset, bool]): Whether it has not been submitted again since.
        resubmitted_at (Union[None, Unset, datetime.datetime]): When it was submitted again. Null while it is being
            revised, and when the reopening ended without that.
    """

    change_request_uuid: Union[Unset, UUID] = UNSET
    message: Union[Unset, str] = UNSET
    reopened_at: Union[Unset, datetime.datetime] = UNSET
    reopened_by_name: Union[None, Unset, str] = UNSET
    due_at: Union[None, Unset, datetime.datetime] = UNSET
    is_being_revised: Union[Unset, bool] = UNSET
    resubmitted_at: Union[None, Unset, datetime.datetime] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        change_request_uuid: Union[Unset, str] = UNSET
        if not isinstance(self.change_request_uuid, Unset):
            change_request_uuid = str(self.change_request_uuid)

        message = self.message

        reopened_at: Union[Unset, str] = UNSET
        if not isinstance(self.reopened_at, Unset):
            reopened_at = self.reopened_at.isoformat()

        reopened_by_name: Union[None, Unset, str]
        if isinstance(self.reopened_by_name, Unset):
            reopened_by_name = UNSET
        else:
            reopened_by_name = self.reopened_by_name

        due_at: Union[None, Unset, str]
        if isinstance(self.due_at, Unset):
            due_at = UNSET
        elif isinstance(self.due_at, datetime.datetime):
            due_at = self.due_at.isoformat()
        else:
            due_at = self.due_at

        is_being_revised = self.is_being_revised

        resubmitted_at: Union[None, Unset, str]
        if isinstance(self.resubmitted_at, Unset):
            resubmitted_at = UNSET
        elif isinstance(self.resubmitted_at, datetime.datetime):
            resubmitted_at = self.resubmitted_at.isoformat()
        else:
            resubmitted_at = self.resubmitted_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if change_request_uuid is not UNSET:
            field_dict["change_request_uuid"] = change_request_uuid
        if message is not UNSET:
            field_dict["message"] = message
        if reopened_at is not UNSET:
            field_dict["reopened_at"] = reopened_at
        if reopened_by_name is not UNSET:
            field_dict["reopened_by_name"] = reopened_by_name
        if due_at is not UNSET:
            field_dict["due_at"] = due_at
        if is_being_revised is not UNSET:
            field_dict["is_being_revised"] = is_being_revised
        if resubmitted_at is not UNSET:
            field_dict["resubmitted_at"] = resubmitted_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _change_request_uuid = d.pop("change_request_uuid", UNSET)
        change_request_uuid: Union[Unset, UUID]
        if isinstance(_change_request_uuid, Unset):
            change_request_uuid = UNSET
        else:
            change_request_uuid = UUID(_change_request_uuid)

        message = d.pop("message", UNSET)

        _reopened_at = d.pop("reopened_at", UNSET)
        reopened_at: Union[Unset, datetime.datetime]
        if isinstance(_reopened_at, Unset):
            reopened_at = UNSET
        else:
            reopened_at = isoparse(_reopened_at)

        def _parse_reopened_by_name(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        reopened_by_name = _parse_reopened_by_name(d.pop("reopened_by_name", UNSET))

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

        is_being_revised = d.pop("is_being_revised", UNSET)

        def _parse_resubmitted_at(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resubmitted_at_type_0 = isoparse(data)

                return resubmitted_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        resubmitted_at = _parse_resubmitted_at(d.pop("resubmitted_at", UNSET))

        step_contribution_reopening = cls(
            change_request_uuid=change_request_uuid,
            message=message,
            reopened_at=reopened_at,
            reopened_by_name=reopened_by_name,
            due_at=due_at,
            is_being_revised=is_being_revised,
            resubmitted_at=resubmitted_at,
        )

        step_contribution_reopening.additional_properties = d
        return step_contribution_reopening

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
