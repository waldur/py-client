import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.proposal_states import ProposalStates
from ..models.result_notice_enum import ResultNoticeEnum
from ..models.round_missing_result_notice_reason_enum import RoundMissingResultNoticeReasonEnum

T = TypeVar("T", bound="RoundMissingResultNotice")


@_attrs_define
class RoundMissingResultNotice:
    """
    Attributes:
        proposal_uuid (UUID):
        proposal_name (str):
        proposal_slug (str):
        proposal_state (ProposalStates):
        notice (ResultNoticeEnum):
        reason (Union[None, RoundMissingResultNoticeReasonEnum]): Why it was not sent, when known. failed: the mail
            server could not be reached or refused it; disabled: the notification is switched off on this site; opted_out:
            the recipient switched it off; no_rule: no notification or rule sends it (the notification is not registered, or
            the award response step has no enabled rule telling the applicant it started); no_recipient: the applicant has
            no email address; decision_held: the decision could not be released when the results were published -- publish
            them again. Null when unknown, as while the mail is still queued.
        last_attempt_at (Union[None, datetime.datetime]): When the last copy of the notice was recorded, failed or not
            sent; null when none was.
    """

    proposal_uuid: UUID
    proposal_name: str
    proposal_slug: str
    proposal_state: ProposalStates
    notice: ResultNoticeEnum
    reason: Union[None, RoundMissingResultNoticeReasonEnum]
    last_attempt_at: Union[None, datetime.datetime]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        proposal_uuid = str(self.proposal_uuid)

        proposal_name = self.proposal_name

        proposal_slug = self.proposal_slug

        proposal_state = self.proposal_state.value

        notice = self.notice.value

        reason: Union[None, str]
        if isinstance(self.reason, RoundMissingResultNoticeReasonEnum):
            reason = self.reason.value
        else:
            reason = self.reason

        last_attempt_at: Union[None, str]
        if isinstance(self.last_attempt_at, datetime.datetime):
            last_attempt_at = self.last_attempt_at.isoformat()
        else:
            last_attempt_at = self.last_attempt_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "proposal_uuid": proposal_uuid,
                "proposal_name": proposal_name,
                "proposal_slug": proposal_slug,
                "proposal_state": proposal_state,
                "notice": notice,
                "reason": reason,
                "last_attempt_at": last_attempt_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        proposal_uuid = UUID(d.pop("proposal_uuid"))

        proposal_name = d.pop("proposal_name")

        proposal_slug = d.pop("proposal_slug")

        proposal_state = ProposalStates(d.pop("proposal_state"))

        notice = ResultNoticeEnum(d.pop("notice"))

        def _parse_reason(data: object) -> Union[None, RoundMissingResultNoticeReasonEnum]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reason_type_0 = RoundMissingResultNoticeReasonEnum(data)

                return reason_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, RoundMissingResultNoticeReasonEnum], data)

        reason = _parse_reason(d.pop("reason"))

        def _parse_last_attempt_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_attempt_at_type_0 = isoparse(data)

                return last_attempt_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        last_attempt_at = _parse_last_attempt_at(d.pop("last_attempt_at"))

        round_missing_result_notice = cls(
            proposal_uuid=proposal_uuid,
            proposal_name=proposal_name,
            proposal_slug=proposal_slug,
            proposal_state=proposal_state,
            notice=notice,
            reason=reason,
            last_attempt_at=last_attempt_at,
        )

        round_missing_result_notice.additional_properties = d
        return round_missing_result_notice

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
