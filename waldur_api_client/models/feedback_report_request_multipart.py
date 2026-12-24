import json
from collections.abc import Mapping as _Mapping
from io import BytesIO
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..models.sentiment_enum import SentimentEnum
from ..types import UNSET, File, Unset

if TYPE_CHECKING:
    from ..models.feedback_report_request_multipart_context import FeedbackReportRequestMultipartContext


T = TypeVar("T", bound="FeedbackReportRequestMultipart")


@_attrs_define
class FeedbackReportRequestMultipart:
    """
    Attributes:
        collector (Union[None, UUID]):
        sentiment (SentimentEnum):
        comment (str):
        context (Union[Unset, FeedbackReportRequestMultipartContext]):
        screenshot (Union[Unset, File]):
    """

    collector: Union[None, UUID]
    sentiment: SentimentEnum
    comment: str
    context: Union[Unset, "FeedbackReportRequestMultipartContext"] = UNSET
    screenshot: Union[Unset, File] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        collector: Union[None, str]
        if isinstance(self.collector, UUID):
            collector = str(self.collector)
        else:
            collector = self.collector

        sentiment = self.sentiment.value

        comment = self.comment

        context: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.context, Unset):
            context = self.context.to_dict()

        screenshot: Union[Unset, types.FileTypes] = UNSET
        if not isinstance(self.screenshot, Unset):
            screenshot = self.screenshot.to_tuple()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "collector": collector,
                "sentiment": sentiment,
                "comment": comment,
            }
        )
        if context is not UNSET:
            field_dict["context"] = context
        if screenshot is not UNSET:
            field_dict["screenshot"] = screenshot

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if isinstance(self.collector, UUID):
            files.append(("collector", (None, str(self.collector), "text/plain")))
        else:
            files.append(("collector", (None, str(self.collector).encode(), "text/plain")))

        files.append(("sentiment", (None, str(self.sentiment.value).encode(), "text/plain")))

        files.append(("comment", (None, str(self.comment).encode(), "text/plain")))

        if not isinstance(self.context, Unset):
            files.append(("context", (None, json.dumps(self.context.to_dict()).encode(), "application/json")))

        if not isinstance(self.screenshot, Unset):
            files.append(("screenshot", self.screenshot.to_tuple()))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.feedback_report_request_multipart_context import FeedbackReportRequestMultipartContext

        d = dict(src_dict)

        def _parse_collector(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                collector_type_0 = UUID(data)

                return collector_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        collector = _parse_collector(d.pop("collector"))

        sentiment = SentimentEnum(d.pop("sentiment"))

        comment = d.pop("comment")

        _context = d.pop("context", UNSET)
        context: Union[Unset, FeedbackReportRequestMultipartContext]
        if isinstance(_context, Unset):
            context = UNSET
        else:
            context = FeedbackReportRequestMultipartContext.from_dict(_context)

        _screenshot = d.pop("screenshot", UNSET)
        screenshot: Union[Unset, File]
        if isinstance(_screenshot, Unset):
            screenshot = UNSET
        else:
            screenshot = File(payload=BytesIO(_screenshot))

        feedback_report_request_multipart = cls(
            collector=collector,
            sentiment=sentiment,
            comment=comment,
            context=context,
            screenshot=screenshot,
        )

        feedback_report_request_multipart.additional_properties = d
        return feedback_report_request_multipart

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
