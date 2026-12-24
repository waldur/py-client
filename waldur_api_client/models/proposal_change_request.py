import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.resolution_enum import ResolutionEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="ProposalChangeRequest")


@_attrs_define
class ProposalChangeRequest:
    """
    Attributes:
        uuid (Union[Unset, UUID]):
        created (Union[Unset, datetime.datetime]):
        step_uuid (Union[Unset, UUID]): UUID of the workflow step instance the changes were asked at.
        step_key (Union[Unset, str]):
        step_name (Union[Unset, str]):
        contribution_uuid (Union[None, UUID, Unset]):
        message (Union[Unset, str]): What is to change, for the applicant, or for the contributor of a reopened
            contribution.
        unlocked_parts (Union[Unset, list[str]]): The parts the applicant may edit while the request is open:
            field:<name>, documents, resources, team, compliance.
        due_at (Union[None, Unset, datetime.datetime]): When the changes are due. Past it, a request to the applicant
            lapses and the step returns to its actor; a reopened contribution stays open.
        is_open (Union[Unset, bool]):
        closed_at (Union[None, Unset, datetime.datetime]):
        resolution (Union[Unset, ResolutionEnum]):
        requested_by_name (Union[None, Unset, str]): Who asked; not told to the applicant team, as the step's actor may
            be one of its evaluators.
    """

    uuid: Union[Unset, UUID] = UNSET
    created: Union[Unset, datetime.datetime] = UNSET
    step_uuid: Union[Unset, UUID] = UNSET
    step_key: Union[Unset, str] = UNSET
    step_name: Union[Unset, str] = UNSET
    contribution_uuid: Union[None, UUID, Unset] = UNSET
    message: Union[Unset, str] = UNSET
    unlocked_parts: Union[Unset, list[str]] = UNSET
    due_at: Union[None, Unset, datetime.datetime] = UNSET
    is_open: Union[Unset, bool] = UNSET
    closed_at: Union[None, Unset, datetime.datetime] = UNSET
    resolution: Union[Unset, ResolutionEnum] = UNSET
    requested_by_name: Union[None, Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid: Union[Unset, str] = UNSET
        if not isinstance(self.uuid, Unset):
            uuid = str(self.uuid)

        created: Union[Unset, str] = UNSET
        if not isinstance(self.created, Unset):
            created = self.created.isoformat()

        step_uuid: Union[Unset, str] = UNSET
        if not isinstance(self.step_uuid, Unset):
            step_uuid = str(self.step_uuid)

        step_key = self.step_key

        step_name = self.step_name

        contribution_uuid: Union[None, Unset, str]
        if isinstance(self.contribution_uuid, Unset):
            contribution_uuid = UNSET
        elif isinstance(self.contribution_uuid, UUID):
            contribution_uuid = str(self.contribution_uuid)
        else:
            contribution_uuid = self.contribution_uuid

        message = self.message

        unlocked_parts: Union[Unset, list[str]] = UNSET
        if not isinstance(self.unlocked_parts, Unset):
            unlocked_parts = self.unlocked_parts

        due_at: Union[None, Unset, str]
        if isinstance(self.due_at, Unset):
            due_at = UNSET
        elif isinstance(self.due_at, datetime.datetime):
            due_at = self.due_at.isoformat()
        else:
            due_at = self.due_at

        is_open = self.is_open

        closed_at: Union[None, Unset, str]
        if isinstance(self.closed_at, Unset):
            closed_at = UNSET
        elif isinstance(self.closed_at, datetime.datetime):
            closed_at = self.closed_at.isoformat()
        else:
            closed_at = self.closed_at

        resolution: Union[Unset, str] = UNSET
        if not isinstance(self.resolution, Unset):
            resolution = self.resolution.value

        requested_by_name: Union[None, Unset, str]
        if isinstance(self.requested_by_name, Unset):
            requested_by_name = UNSET
        else:
            requested_by_name = self.requested_by_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if created is not UNSET:
            field_dict["created"] = created
        if step_uuid is not UNSET:
            field_dict["step_uuid"] = step_uuid
        if step_key is not UNSET:
            field_dict["step_key"] = step_key
        if step_name is not UNSET:
            field_dict["step_name"] = step_name
        if contribution_uuid is not UNSET:
            field_dict["contribution_uuid"] = contribution_uuid
        if message is not UNSET:
            field_dict["message"] = message
        if unlocked_parts is not UNSET:
            field_dict["unlocked_parts"] = unlocked_parts
        if due_at is not UNSET:
            field_dict["due_at"] = due_at
        if is_open is not UNSET:
            field_dict["is_open"] = is_open
        if closed_at is not UNSET:
            field_dict["closed_at"] = closed_at
        if resolution is not UNSET:
            field_dict["resolution"] = resolution
        if requested_by_name is not UNSET:
            field_dict["requested_by_name"] = requested_by_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _uuid = d.pop("uuid", UNSET)
        uuid: Union[Unset, UUID]
        if isinstance(_uuid, Unset):
            uuid = UNSET
        else:
            uuid = UUID(_uuid)

        _created = d.pop("created", UNSET)
        created: Union[Unset, datetime.datetime]
        if isinstance(_created, Unset):
            created = UNSET
        else:
            created = isoparse(_created)

        _step_uuid = d.pop("step_uuid", UNSET)
        step_uuid: Union[Unset, UUID]
        if isinstance(_step_uuid, Unset):
            step_uuid = UNSET
        else:
            step_uuid = UUID(_step_uuid)

        step_key = d.pop("step_key", UNSET)

        step_name = d.pop("step_name", UNSET)

        def _parse_contribution_uuid(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contribution_uuid_type_0 = UUID(data)

                return contribution_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        contribution_uuid = _parse_contribution_uuid(d.pop("contribution_uuid", UNSET))

        message = d.pop("message", UNSET)

        unlocked_parts = cast(list[str], d.pop("unlocked_parts", UNSET))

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

        is_open = d.pop("is_open", UNSET)

        def _parse_closed_at(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                closed_at_type_0 = isoparse(data)

                return closed_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        closed_at = _parse_closed_at(d.pop("closed_at", UNSET))

        _resolution = d.pop("resolution", UNSET)
        resolution: Union[Unset, ResolutionEnum]
        if isinstance(_resolution, Unset):
            resolution = UNSET
        else:
            resolution = ResolutionEnum(_resolution)

        def _parse_requested_by_name(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        requested_by_name = _parse_requested_by_name(d.pop("requested_by_name", UNSET))

        proposal_change_request = cls(
            uuid=uuid,
            created=created,
            step_uuid=step_uuid,
            step_key=step_key,
            step_name=step_name,
            contribution_uuid=contribution_uuid,
            message=message,
            unlocked_parts=unlocked_parts,
            due_at=due_at,
            is_open=is_open,
            closed_at=closed_at,
            resolution=resolution,
            requested_by_name=requested_by_name,
        )

        proposal_change_request.additional_properties = d
        return proposal_change_request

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
