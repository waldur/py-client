from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.feedback_report_state_enum import FeedbackReportStateEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="PatchedFeedbackReportTriageRequest")


@_attrs_define
class PatchedFeedbackReportTriageRequest:
    """
    Attributes:
        state (Union[Unset, FeedbackReportStateEnum]):
        resolution_message (Union[Unset, str]): Shown to the author.
        screenshot_shareable (Union[Unset, bool]): Staff looked at the screenshot and found nothing in it that may not
            leave the deployment.
        assignee (Union[None, UUID, Unset]):
        tags (Union[Unset, list[str]]):
        internal_note (Union[Unset, str]):
        duplicate_of (Union[None, UUID, Unset]):
    """

    state: Union[Unset, FeedbackReportStateEnum] = UNSET
    resolution_message: Union[Unset, str] = UNSET
    screenshot_shareable: Union[Unset, bool] = UNSET
    assignee: Union[None, UUID, Unset] = UNSET
    tags: Union[Unset, list[str]] = UNSET
    internal_note: Union[Unset, str] = UNSET
    duplicate_of: Union[None, UUID, Unset] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        state: Union[Unset, str] = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        resolution_message = self.resolution_message

        screenshot_shareable = self.screenshot_shareable

        assignee: Union[None, Unset, str]
        if isinstance(self.assignee, Unset):
            assignee = UNSET
        elif isinstance(self.assignee, UUID):
            assignee = str(self.assignee)
        else:
            assignee = self.assignee

        tags: Union[Unset, list[str]] = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        internal_note = self.internal_note

        duplicate_of: Union[None, Unset, str]
        if isinstance(self.duplicate_of, Unset):
            duplicate_of = UNSET
        elif isinstance(self.duplicate_of, UUID):
            duplicate_of = str(self.duplicate_of)
        else:
            duplicate_of = self.duplicate_of

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if state is not UNSET:
            field_dict["state"] = state
        if resolution_message is not UNSET:
            field_dict["resolution_message"] = resolution_message
        if screenshot_shareable is not UNSET:
            field_dict["screenshot_shareable"] = screenshot_shareable
        if assignee is not UNSET:
            field_dict["assignee"] = assignee
        if tags is not UNSET:
            field_dict["tags"] = tags
        if internal_note is not UNSET:
            field_dict["internal_note"] = internal_note
        if duplicate_of is not UNSET:
            field_dict["duplicate_of"] = duplicate_of

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _state = d.pop("state", UNSET)
        state: Union[Unset, FeedbackReportStateEnum]
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = FeedbackReportStateEnum(_state)

        resolution_message = d.pop("resolution_message", UNSET)

        screenshot_shareable = d.pop("screenshot_shareable", UNSET)

        def _parse_assignee(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assignee_type_0 = UUID(data)

                return assignee_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        assignee = _parse_assignee(d.pop("assignee", UNSET))

        tags = cast(list[str], d.pop("tags", UNSET))

        internal_note = d.pop("internal_note", UNSET)

        def _parse_duplicate_of(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                duplicate_of_type_0 = UUID(data)

                return duplicate_of_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        duplicate_of = _parse_duplicate_of(d.pop("duplicate_of", UNSET))

        patched_feedback_report_triage_request = cls(
            state=state,
            resolution_message=resolution_message,
            screenshot_shareable=screenshot_shareable,
            assignee=assignee,
            tags=tags,
            internal_note=internal_note,
            duplicate_of=duplicate_of,
        )

        patched_feedback_report_triage_request.additional_properties = d
        return patched_feedback_report_triage_request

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
