from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.feedback_export_author_enum import FeedbackExportAuthorEnum
from ..models.feedback_export_comment_enum import FeedbackExportCommentEnum
from ..models.feedback_export_organizations_enum import FeedbackExportOrganizationsEnum
from ..models.feedback_export_screenshots_enum import FeedbackExportScreenshotsEnum
from ..models.feedback_export_timestamps_enum import FeedbackExportTimestampsEnum
from ..models.feedback_export_triage_field_enum import FeedbackExportTriageFieldEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="FeedbackReportExportRequest")


@_attrs_define
class FeedbackReportExportRequest:
    """
    Attributes:
        uuids (Union[Unset, list[UUID]]): Export only these reports.
        author (Union[Unset, FeedbackExportAuthorEnum]):  Default: FeedbackExportAuthorEnum.PSEUDONYM.
        organizations (Union[Unset, FeedbackExportOrganizationsEnum]):  Default:
            FeedbackExportOrganizationsEnum.PSEUDONYM.
        comment (Union[Unset, FeedbackExportCommentEnum]):  Default: FeedbackExportCommentEnum.SCRUB.
        screenshots (Union[Unset, FeedbackExportScreenshotsEnum]):  Default: FeedbackExportScreenshotsEnum.SHAREABLE.
        timestamps (Union[Unset, FeedbackExportTimestampsEnum]):  Default: FeedbackExportTimestampsEnum.DATE.
        triage_fields (Union[Unset, list[FeedbackExportTriageFieldEnum]]): Triage fields to add to the state and tags.
        sentry_event_id (Union[Unset, bool]):  Default: False.
    """

    uuids: Union[Unset, list[UUID]] = UNSET
    author: Union[Unset, FeedbackExportAuthorEnum] = FeedbackExportAuthorEnum.PSEUDONYM
    organizations: Union[Unset, FeedbackExportOrganizationsEnum] = FeedbackExportOrganizationsEnum.PSEUDONYM
    comment: Union[Unset, FeedbackExportCommentEnum] = FeedbackExportCommentEnum.SCRUB
    screenshots: Union[Unset, FeedbackExportScreenshotsEnum] = FeedbackExportScreenshotsEnum.SHAREABLE
    timestamps: Union[Unset, FeedbackExportTimestampsEnum] = FeedbackExportTimestampsEnum.DATE
    triage_fields: Union[Unset, list[FeedbackExportTriageFieldEnum]] = UNSET
    sentry_event_id: Union[Unset, bool] = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuids: Union[Unset, list[str]] = UNSET
        if not isinstance(self.uuids, Unset):
            uuids = []
            for uuids_item_data in self.uuids:
                uuids_item = str(uuids_item_data)
                uuids.append(uuids_item)

        author: Union[Unset, str] = UNSET
        if not isinstance(self.author, Unset):
            author = self.author.value

        organizations: Union[Unset, str] = UNSET
        if not isinstance(self.organizations, Unset):
            organizations = self.organizations.value

        comment: Union[Unset, str] = UNSET
        if not isinstance(self.comment, Unset):
            comment = self.comment.value

        screenshots: Union[Unset, str] = UNSET
        if not isinstance(self.screenshots, Unset):
            screenshots = self.screenshots.value

        timestamps: Union[Unset, str] = UNSET
        if not isinstance(self.timestamps, Unset):
            timestamps = self.timestamps.value

        triage_fields: Union[Unset, list[str]] = UNSET
        if not isinstance(self.triage_fields, Unset):
            triage_fields = []
            for triage_fields_item_data in self.triage_fields:
                triage_fields_item = triage_fields_item_data.value
                triage_fields.append(triage_fields_item)

        sentry_event_id = self.sentry_event_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if uuids is not UNSET:
            field_dict["uuids"] = uuids
        if author is not UNSET:
            field_dict["author"] = author
        if organizations is not UNSET:
            field_dict["organizations"] = organizations
        if comment is not UNSET:
            field_dict["comment"] = comment
        if screenshots is not UNSET:
            field_dict["screenshots"] = screenshots
        if timestamps is not UNSET:
            field_dict["timestamps"] = timestamps
        if triage_fields is not UNSET:
            field_dict["triage_fields"] = triage_fields
        if sentry_event_id is not UNSET:
            field_dict["sentry_event_id"] = sentry_event_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuids = []
        _uuids = d.pop("uuids", UNSET)
        for uuids_item_data in _uuids or []:
            uuids_item = UUID(uuids_item_data)

            uuids.append(uuids_item)

        _author = d.pop("author", UNSET)
        author: Union[Unset, FeedbackExportAuthorEnum]
        if isinstance(_author, Unset):
            author = UNSET
        else:
            author = FeedbackExportAuthorEnum(_author)

        _organizations = d.pop("organizations", UNSET)
        organizations: Union[Unset, FeedbackExportOrganizationsEnum]
        if isinstance(_organizations, Unset):
            organizations = UNSET
        else:
            organizations = FeedbackExportOrganizationsEnum(_organizations)

        _comment = d.pop("comment", UNSET)
        comment: Union[Unset, FeedbackExportCommentEnum]
        if isinstance(_comment, Unset):
            comment = UNSET
        else:
            comment = FeedbackExportCommentEnum(_comment)

        _screenshots = d.pop("screenshots", UNSET)
        screenshots: Union[Unset, FeedbackExportScreenshotsEnum]
        if isinstance(_screenshots, Unset):
            screenshots = UNSET
        else:
            screenshots = FeedbackExportScreenshotsEnum(_screenshots)

        _timestamps = d.pop("timestamps", UNSET)
        timestamps: Union[Unset, FeedbackExportTimestampsEnum]
        if isinstance(_timestamps, Unset):
            timestamps = UNSET
        else:
            timestamps = FeedbackExportTimestampsEnum(_timestamps)

        triage_fields = []
        _triage_fields = d.pop("triage_fields", UNSET)
        for triage_fields_item_data in _triage_fields or []:
            triage_fields_item = FeedbackExportTriageFieldEnum(triage_fields_item_data)

            triage_fields.append(triage_fields_item)

        sentry_event_id = d.pop("sentry_event_id", UNSET)

        feedback_report_export_request = cls(
            uuids=uuids,
            author=author,
            organizations=organizations,
            comment=comment,
            screenshots=screenshots,
            timestamps=timestamps,
            triage_fields=triage_fields,
            sentry_event_id=sentry_event_id,
        )

        feedback_report_export_request.additional_properties = d
        return feedback_report_export_request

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
