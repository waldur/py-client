import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.feedback_report_state_enum import FeedbackReportStateEnum
from ..models.sentiment_enum import SentimentEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.feedback_report_staff_context import FeedbackReportStaffContext
    from ..models.feedback_report_staff_organization_uuids import FeedbackReportStaffOrganizationUuids


T = TypeVar("T", bound="FeedbackReportStaff")


@_attrs_define
class FeedbackReportStaff:
    """
    Attributes:
        uuid (UUID):
        created (datetime.datetime):
        collector_uuid (Union[None, UUID]):
        collector_name (str):
        organization_names (list[str]):
        sentiment (SentimentEnum):
        comment (str):
        closed_at (Union[None, datetime.datetime]):
        user_uuid (UUID):
        user_full_name (str):
        user_email (str):
        backend_version (str):
        assignee_full_name (str):
        issue_uuid (Union[None, UUID]):
        issue_key (str):
        backend_id (str):
        context (Union[Unset, FeedbackReportStaffContext]):
        screenshot (Union[Unset, str]):
        state (Union[Unset, FeedbackReportStateEnum]):
        resolution_message (Union[Unset, str]): Shown to the author.
        organization_uuids (Union[Unset, FeedbackReportStaffOrganizationUuids]):
        screenshot_shareable (Union[Unset, bool]): Staff looked at the screenshot and found nothing in it that may not
            leave the deployment.
        assignee (Union[None, UUID, Unset]):
        tags (Union[Unset, list[str]]):
        internal_note (Union[Unset, str]):
        duplicate_of (Union[None, UUID, Unset]):
    """

    uuid: UUID
    created: datetime.datetime
    collector_uuid: Union[None, UUID]
    collector_name: str
    organization_names: list[str]
    sentiment: SentimentEnum
    comment: str
    closed_at: Union[None, datetime.datetime]
    user_uuid: UUID
    user_full_name: str
    user_email: str
    backend_version: str
    assignee_full_name: str
    issue_uuid: Union[None, UUID]
    issue_key: str
    backend_id: str
    context: Union[Unset, "FeedbackReportStaffContext"] = UNSET
    screenshot: Union[Unset, str] = UNSET
    state: Union[Unset, FeedbackReportStateEnum] = UNSET
    resolution_message: Union[Unset, str] = UNSET
    organization_uuids: Union[Unset, "FeedbackReportStaffOrganizationUuids"] = UNSET
    screenshot_shareable: Union[Unset, bool] = UNSET
    assignee: Union[None, UUID, Unset] = UNSET
    tags: Union[Unset, list[str]] = UNSET
    internal_note: Union[Unset, str] = UNSET
    duplicate_of: Union[None, UUID, Unset] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = str(self.uuid)

        created = self.created.isoformat()

        collector_uuid: Union[None, str]
        if isinstance(self.collector_uuid, UUID):
            collector_uuid = str(self.collector_uuid)
        else:
            collector_uuid = self.collector_uuid

        collector_name = self.collector_name

        organization_names = self.organization_names

        sentiment = self.sentiment.value

        comment = self.comment

        closed_at: Union[None, str]
        if isinstance(self.closed_at, datetime.datetime):
            closed_at = self.closed_at.isoformat()
        else:
            closed_at = self.closed_at

        user_uuid = str(self.user_uuid)

        user_full_name = self.user_full_name

        user_email = self.user_email

        backend_version = self.backend_version

        assignee_full_name = self.assignee_full_name

        issue_uuid: Union[None, str]
        if isinstance(self.issue_uuid, UUID):
            issue_uuid = str(self.issue_uuid)
        else:
            issue_uuid = self.issue_uuid

        issue_key = self.issue_key

        backend_id = self.backend_id

        context: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.context, Unset):
            context = self.context.to_dict()

        screenshot = self.screenshot

        state: Union[Unset, str] = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        resolution_message = self.resolution_message

        organization_uuids: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.organization_uuids, Unset):
            organization_uuids = self.organization_uuids.to_dict()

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
        field_dict.update(
            {
                "uuid": uuid,
                "created": created,
                "collector_uuid": collector_uuid,
                "collector_name": collector_name,
                "organization_names": organization_names,
                "sentiment": sentiment,
                "comment": comment,
                "closed_at": closed_at,
                "user_uuid": user_uuid,
                "user_full_name": user_full_name,
                "user_email": user_email,
                "backend_version": backend_version,
                "assignee_full_name": assignee_full_name,
                "issue_uuid": issue_uuid,
                "issue_key": issue_key,
                "backend_id": backend_id,
            }
        )
        if context is not UNSET:
            field_dict["context"] = context
        if screenshot is not UNSET:
            field_dict["screenshot"] = screenshot
        if state is not UNSET:
            field_dict["state"] = state
        if resolution_message is not UNSET:
            field_dict["resolution_message"] = resolution_message
        if organization_uuids is not UNSET:
            field_dict["organization_uuids"] = organization_uuids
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
        from ..models.feedback_report_staff_context import FeedbackReportStaffContext
        from ..models.feedback_report_staff_organization_uuids import FeedbackReportStaffOrganizationUuids

        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        created = isoparse(d.pop("created"))

        def _parse_collector_uuid(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                collector_uuid_type_0 = UUID(data)

                return collector_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        collector_uuid = _parse_collector_uuid(d.pop("collector_uuid"))

        collector_name = d.pop("collector_name")

        organization_names = cast(list[str], d.pop("organization_names"))

        sentiment = SentimentEnum(d.pop("sentiment"))

        comment = d.pop("comment")

        def _parse_closed_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                closed_at_type_0 = isoparse(data)

                return closed_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        closed_at = _parse_closed_at(d.pop("closed_at"))

        user_uuid = UUID(d.pop("user_uuid"))

        user_full_name = d.pop("user_full_name")

        user_email = d.pop("user_email")

        backend_version = d.pop("backend_version")

        assignee_full_name = d.pop("assignee_full_name")

        def _parse_issue_uuid(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                issue_uuid_type_0 = UUID(data)

                return issue_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        issue_uuid = _parse_issue_uuid(d.pop("issue_uuid"))

        issue_key = d.pop("issue_key")

        backend_id = d.pop("backend_id")

        _context = d.pop("context", UNSET)
        context: Union[Unset, FeedbackReportStaffContext]
        if isinstance(_context, Unset):
            context = UNSET
        else:
            context = FeedbackReportStaffContext.from_dict(_context)

        screenshot = d.pop("screenshot", UNSET)

        _state = d.pop("state", UNSET)
        state: Union[Unset, FeedbackReportStateEnum]
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = FeedbackReportStateEnum(_state)

        resolution_message = d.pop("resolution_message", UNSET)

        _organization_uuids = d.pop("organization_uuids", UNSET)
        organization_uuids: Union[Unset, FeedbackReportStaffOrganizationUuids]
        if isinstance(_organization_uuids, Unset):
            organization_uuids = UNSET
        else:
            organization_uuids = FeedbackReportStaffOrganizationUuids.from_dict(_organization_uuids)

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

        feedback_report_staff = cls(
            uuid=uuid,
            created=created,
            collector_uuid=collector_uuid,
            collector_name=collector_name,
            organization_names=organization_names,
            sentiment=sentiment,
            comment=comment,
            closed_at=closed_at,
            user_uuid=user_uuid,
            user_full_name=user_full_name,
            user_email=user_email,
            backend_version=backend_version,
            assignee_full_name=assignee_full_name,
            issue_uuid=issue_uuid,
            issue_key=issue_key,
            backend_id=backend_id,
            context=context,
            screenshot=screenshot,
            state=state,
            resolution_message=resolution_message,
            organization_uuids=organization_uuids,
            screenshot_shareable=screenshot_shareable,
            assignee=assignee,
            tags=tags,
            internal_note=internal_note,
            duplicate_of=duplicate_of,
        )

        feedback_report_staff.additional_properties = d
        return feedback_report_staff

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
