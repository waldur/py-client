import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

if TYPE_CHECKING:
    from ..models.reviewed_member import ReviewedMember


T = TypeVar("T", bound="ProjectPermissionReview")


@_attrs_define
class ProjectPermissionReview:
    """
    Attributes:
        url (str):
        uuid (UUID):
        reviewer_full_name (Union[None, str]):
        reviewer_uuid (Union[None, UUID]):
        is_pending (bool):
        created (datetime.datetime):
        closed (Union[None, datetime.datetime]):
        confirmed_members (list['ReviewedMember']): Who was on the team when the review was completed.
        removed_members (list['ReviewedMember']): Who lost their role while the review was open.
        project_uuid (UUID):
        project_name (str):
        is_overdue (bool): Still pending a month after it opened. From then on it also reaches the people in the
            organization who may remove members.
        show_popup (bool): Whether the organization shows the review as a pop-up.
    """

    url: str
    uuid: UUID
    reviewer_full_name: Union[None, str]
    reviewer_uuid: Union[None, UUID]
    is_pending: bool
    created: datetime.datetime
    closed: Union[None, datetime.datetime]
    confirmed_members: list["ReviewedMember"]
    removed_members: list["ReviewedMember"]
    project_uuid: UUID
    project_name: str
    is_overdue: bool
    show_popup: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        uuid = str(self.uuid)

        reviewer_full_name: Union[None, str]
        reviewer_full_name = self.reviewer_full_name

        reviewer_uuid: Union[None, str]
        if isinstance(self.reviewer_uuid, UUID):
            reviewer_uuid = str(self.reviewer_uuid)
        else:
            reviewer_uuid = self.reviewer_uuid

        is_pending = self.is_pending

        created = self.created.isoformat()

        closed: Union[None, str]
        if isinstance(self.closed, datetime.datetime):
            closed = self.closed.isoformat()
        else:
            closed = self.closed

        confirmed_members = []
        for confirmed_members_item_data in self.confirmed_members:
            confirmed_members_item = confirmed_members_item_data.to_dict()
            confirmed_members.append(confirmed_members_item)

        removed_members = []
        for removed_members_item_data in self.removed_members:
            removed_members_item = removed_members_item_data.to_dict()
            removed_members.append(removed_members_item)

        project_uuid = str(self.project_uuid)

        project_name = self.project_name

        is_overdue = self.is_overdue

        show_popup = self.show_popup

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "url": url,
                "uuid": uuid,
                "reviewer_full_name": reviewer_full_name,
                "reviewer_uuid": reviewer_uuid,
                "is_pending": is_pending,
                "created": created,
                "closed": closed,
                "confirmed_members": confirmed_members,
                "removed_members": removed_members,
                "project_uuid": project_uuid,
                "project_name": project_name,
                "is_overdue": is_overdue,
                "show_popup": show_popup,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.reviewed_member import ReviewedMember

        d = dict(src_dict)
        url = d.pop("url")

        uuid = UUID(d.pop("uuid"))

        def _parse_reviewer_full_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        reviewer_full_name = _parse_reviewer_full_name(d.pop("reviewer_full_name"))

        def _parse_reviewer_uuid(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reviewer_uuid_type_0 = UUID(data)

                return reviewer_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        reviewer_uuid = _parse_reviewer_uuid(d.pop("reviewer_uuid"))

        is_pending = d.pop("is_pending")

        created = isoparse(d.pop("created"))

        def _parse_closed(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                closed_type_0 = isoparse(data)

                return closed_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        closed = _parse_closed(d.pop("closed"))

        confirmed_members = []
        _confirmed_members = d.pop("confirmed_members")
        for confirmed_members_item_data in _confirmed_members:
            confirmed_members_item = ReviewedMember.from_dict(confirmed_members_item_data)

            confirmed_members.append(confirmed_members_item)

        removed_members = []
        _removed_members = d.pop("removed_members")
        for removed_members_item_data in _removed_members:
            removed_members_item = ReviewedMember.from_dict(removed_members_item_data)

            removed_members.append(removed_members_item)

        project_uuid = UUID(d.pop("project_uuid"))

        project_name = d.pop("project_name")

        is_overdue = d.pop("is_overdue")

        show_popup = d.pop("show_popup")

        project_permission_review = cls(
            url=url,
            uuid=uuid,
            reviewer_full_name=reviewer_full_name,
            reviewer_uuid=reviewer_uuid,
            is_pending=is_pending,
            created=created,
            closed=closed,
            confirmed_members=confirmed_members,
            removed_members=removed_members,
            project_uuid=project_uuid,
            project_name=project_name,
            is_overdue=is_overdue,
            show_popup=show_popup,
        )

        project_permission_review.additional_properties = d
        return project_permission_review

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
