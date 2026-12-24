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
    from ..models.feedback_report_context import FeedbackReportContext


T = TypeVar("T", bound="FeedbackReport")


@_attrs_define
class FeedbackReport:
    """
    Attributes:
        uuid (UUID):
        created (datetime.datetime):
        collector_uuid (Union[None, UUID]):
        collector_name (str):
        organization_names (list[str]):
        sentiment (SentimentEnum):
        comment (str):
        state (FeedbackReportStateEnum):
        resolution_message (str): Shown to the author.
        closed_at (Union[None, datetime.datetime]):
        context (Union[Unset, FeedbackReportContext]):
        screenshot (Union[Unset, str]):
    """

    uuid: UUID
    created: datetime.datetime
    collector_uuid: Union[None, UUID]
    collector_name: str
    organization_names: list[str]
    sentiment: SentimentEnum
    comment: str
    state: FeedbackReportStateEnum
    resolution_message: str
    closed_at: Union[None, datetime.datetime]
    context: Union[Unset, "FeedbackReportContext"] = UNSET
    screenshot: Union[Unset, str] = UNSET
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

        state = self.state.value

        resolution_message = self.resolution_message

        closed_at: Union[None, str]
        if isinstance(self.closed_at, datetime.datetime):
            closed_at = self.closed_at.isoformat()
        else:
            closed_at = self.closed_at

        context: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.context, Unset):
            context = self.context.to_dict()

        screenshot = self.screenshot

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
                "state": state,
                "resolution_message": resolution_message,
                "closed_at": closed_at,
            }
        )
        if context is not UNSET:
            field_dict["context"] = context
        if screenshot is not UNSET:
            field_dict["screenshot"] = screenshot

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.feedback_report_context import FeedbackReportContext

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

        state = FeedbackReportStateEnum(d.pop("state"))

        resolution_message = d.pop("resolution_message")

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

        _context = d.pop("context", UNSET)
        context: Union[Unset, FeedbackReportContext]
        if isinstance(_context, Unset):
            context = UNSET
        else:
            context = FeedbackReportContext.from_dict(_context)

        screenshot = d.pop("screenshot", UNSET)

        feedback_report = cls(
            uuid=uuid,
            created=created,
            collector_uuid=collector_uuid,
            collector_name=collector_name,
            organization_names=organization_names,
            sentiment=sentiment,
            comment=comment,
            state=state,
            resolution_message=resolution_message,
            closed_at=closed_at,
            context=context,
            screenshot=screenshot,
        )

        feedback_report.additional_properties = d
        return feedback_report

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
