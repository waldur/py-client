import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.contribution_approval_status_enum import ContributionApprovalStatusEnum

if TYPE_CHECKING:
    from ..models.contribution_question_comment import ContributionQuestionComment


T = TypeVar("T", bound="ContributionApproval")


@_attrs_define
class ContributionApproval:
    """
    Attributes:
        uuid (UUID):
        status (ContributionApprovalStatusEnum):
        approver_uuid (Union[None, UUID]): Null for whoever may not know who the approver is.
        approver_name (Union[None, str]): The approver's name, or the label their evaluation goes by for whoever may not
            know who they are.
        is_own (bool): Whether the caller is the approver.
        is_current (bool): Whether it is about the contribution as it stands, rather than a version since returned.
        submitted_at (Union[None, datetime.datetime]): When the version it is about was submitted.
        comment (str): What is to change, on a returned one.
        question_comments (list['ContributionQuestionComment']): Comments on single questions of the form, on a returned
            one.
        due_at (Union[None, datetime.datetime]):
        decided_at (Union[None, datetime.datetime]):
    """

    uuid: UUID
    status: ContributionApprovalStatusEnum
    approver_uuid: Union[None, UUID]
    approver_name: Union[None, str]
    is_own: bool
    is_current: bool
    submitted_at: Union[None, datetime.datetime]
    comment: str
    question_comments: list["ContributionQuestionComment"]
    due_at: Union[None, datetime.datetime]
    decided_at: Union[None, datetime.datetime]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = str(self.uuid)

        status = self.status.value

        approver_uuid: Union[None, str]
        if isinstance(self.approver_uuid, UUID):
            approver_uuid = str(self.approver_uuid)
        else:
            approver_uuid = self.approver_uuid

        approver_name: Union[None, str]
        approver_name = self.approver_name

        is_own = self.is_own

        is_current = self.is_current

        submitted_at: Union[None, str]
        if isinstance(self.submitted_at, datetime.datetime):
            submitted_at = self.submitted_at.isoformat()
        else:
            submitted_at = self.submitted_at

        comment = self.comment

        question_comments = []
        for question_comments_item_data in self.question_comments:
            question_comments_item = question_comments_item_data.to_dict()
            question_comments.append(question_comments_item)

        due_at: Union[None, str]
        if isinstance(self.due_at, datetime.datetime):
            due_at = self.due_at.isoformat()
        else:
            due_at = self.due_at

        decided_at: Union[None, str]
        if isinstance(self.decided_at, datetime.datetime):
            decided_at = self.decided_at.isoformat()
        else:
            decided_at = self.decided_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "status": status,
                "approver_uuid": approver_uuid,
                "approver_name": approver_name,
                "is_own": is_own,
                "is_current": is_current,
                "submitted_at": submitted_at,
                "comment": comment,
                "question_comments": question_comments,
                "due_at": due_at,
                "decided_at": decided_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.contribution_question_comment import ContributionQuestionComment

        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        status = ContributionApprovalStatusEnum(d.pop("status"))

        def _parse_approver_uuid(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                approver_uuid_type_0 = UUID(data)

                return approver_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        approver_uuid = _parse_approver_uuid(d.pop("approver_uuid"))

        def _parse_approver_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        approver_name = _parse_approver_name(d.pop("approver_name"))

        is_own = d.pop("is_own")

        is_current = d.pop("is_current")

        def _parse_submitted_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                submitted_at_type_0 = isoparse(data)

                return submitted_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        submitted_at = _parse_submitted_at(d.pop("submitted_at"))

        comment = d.pop("comment")

        question_comments = []
        _question_comments = d.pop("question_comments")
        for question_comments_item_data in _question_comments:
            question_comments_item = ContributionQuestionComment.from_dict(question_comments_item_data)

            question_comments.append(question_comments_item)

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

        def _parse_decided_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decided_at_type_0 = isoparse(data)

                return decided_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        decided_at = _parse_decided_at(d.pop("decided_at"))

        contribution_approval = cls(
            uuid=uuid,
            status=status,
            approver_uuid=approver_uuid,
            approver_name=approver_name,
            is_own=is_own,
            is_current=is_current,
            submitted_at=submitted_at,
            comment=comment,
            question_comments=question_comments,
            due_at=due_at,
            decided_at=decided_at,
        )

        contribution_approval.additional_properties = d
        return contribution_approval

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
