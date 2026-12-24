import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.step_contribution_status import StepContributionStatus

if TYPE_CHECKING:
    from ..models.contribution_approval import ContributionApproval
    from ..models.contribution_delegation_candidate import ContributionDelegationCandidate
    from ..models.step_contribution_reopening import StepContributionReopening
    from ..models.step_contribution_with_answers_recommended_limits_type_0 import (
        StepContributionWithAnswersRecommendedLimitsType0,
    )
    from ..models.technical_assessment_answer import TechnicalAssessmentAnswer


T = TypeVar("T", bound="StepContributionWithAnswers")


@_attrs_define
class StepContributionWithAnswers:
    """
    Attributes:
        uuid (UUID):
        proposal_step_uuid (UUID):
        call_step_uuid (UUID):
        step_name (str):
        is_per_offering (bool):
        is_additional (bool): Whether this is a further assessment of an offering whose own slot holds another: shown
            with its author, it decides nothing unless it is picked.
        is_picked (bool): Whether this one of its offering's several assessments was picked as the one that stands.
        picked_at (Union[None, datetime.datetime]):
        picked_by_full_name (Union[None, str]): Who picked it, for whoever may pick; null for anyone else.
        stands (bool): Whether its verdict is its offering's: of several assessments, the one picked, else the
            offering's own, or the only other submitted once that one is out of the work. True for a contribution of a
            person.
        can_pick (bool): Whether the caller may pick this assessment as the one that stands for its offering, which has
            several submitted.
        can_add_assessment (bool): On an offering's own slot: whether the caller may add an assessment of their own
            beside it.
        requested_offering_uuid (Union[None, UUID]):
        offering_uuid (Union[None, UUID]):
        offering_name (Union[None, str]):
        contributor_uuid (Union[None, UUID]):
        contributor_full_name (Union[None, str]):
        is_lead (bool):
        status (StepContributionStatus):
        outcome (str):
        conditions (str):
        recommended_limits (Union['StepContributionWithAnswersRecommendedLimitsType0', None]): Per-offering slot of a
            step collecting recommended amounts: the amounts its offering's team recommends of each component the proposal
            requests, {<component type>: amount}, in the units of the request's limits; recorded on submission. Null on any
            other slot, and for a reader who may not see them: the applicant team reads them only in a report released to
            it.
        recommendable_components (Union[None, list[str]]): The component types the offering's team may recommend an
            amount of, sorted: those the offering bills by the limit under the call's plan and the proposal requests an
            amount of. Null whenever recommended_limits is.
        comment (str):
        review_uuid (Union[None, UUID]):
        due_at (Union[None, datetime.datetime]): When the contribution is due: its step's deadline, or a later date of
            its own the call's managers gave it.
        step_deadline (Union[None, datetime.datetime]): The deadline of its step; due_at later than it is an extension.
        is_extended (bool): Whether the call's managers gave the contribution more time: a due date of its own, later
            than its step's deadline. A date left behind by a step whose deadline moved without it is not an extension.
        submitted_at (Union[None, datetime.datetime]):
        can_fill (bool):
        checklist_completed (bool):
        unanswered_required_count (int):
        delegate_uuid (Union[None, UUID]): Who the slot is handed to, while they may take it over; hidden from whoever
            may not know who contributed.
        delegate_full_name (Union[None, str]):
        delegated_at (Union[None, datetime.datetime]):
        can_delegate (bool): Whether the caller may hand the slot to someone, or take it back.
        can_accept (bool): Whether the slot is handed to the caller, who has yet to accept it.
        coi_declaration_text (str): The conflict-of-interest declaration taking the slot over asks of the caller, while
            it is handed to them; otherwise the one its delegate confirmed. Empty for the platform's standard declaration,
            or when none is asked for.
        delegation_candidates (list['ContributionDelegationCandidate']): Who the caller may hand the slot to, when they
            may hand it on; empty otherwise.
        reopening (Union['StepContributionReopening', None]): The latest time the call's managers reopened the
            contribution. Null when they never did, and for a reader not told of it: the applicant team, and its
            contributor's peers unless they work from it.
        approvals (list['ContributionApproval']): Who approves the contribution before its step completes, and their
            word on it, earlier versions' included. Empty on a step whose contribution nobody approves, and for a reader who
            is neither its author, nor an approver, nor of the call team.
        can_approve (bool): Whether the caller may approve the contribution, or return it, now.
        user_uuid (Union[None, UUID]):
        user_full_name (Union[None, str]):
        user_image (Union[None, str]):
        answers (list['TechnicalAssessmentAnswer']):
    """

    uuid: UUID
    proposal_step_uuid: UUID
    call_step_uuid: UUID
    step_name: str
    is_per_offering: bool
    is_additional: bool
    is_picked: bool
    picked_at: Union[None, datetime.datetime]
    picked_by_full_name: Union[None, str]
    stands: bool
    can_pick: bool
    can_add_assessment: bool
    requested_offering_uuid: Union[None, UUID]
    offering_uuid: Union[None, UUID]
    offering_name: Union[None, str]
    contributor_uuid: Union[None, UUID]
    contributor_full_name: Union[None, str]
    is_lead: bool
    status: StepContributionStatus
    outcome: str
    conditions: str
    recommended_limits: Union["StepContributionWithAnswersRecommendedLimitsType0", None]
    recommendable_components: Union[None, list[str]]
    comment: str
    review_uuid: Union[None, UUID]
    due_at: Union[None, datetime.datetime]
    step_deadline: Union[None, datetime.datetime]
    is_extended: bool
    submitted_at: Union[None, datetime.datetime]
    can_fill: bool
    checklist_completed: bool
    unanswered_required_count: int
    delegate_uuid: Union[None, UUID]
    delegate_full_name: Union[None, str]
    delegated_at: Union[None, datetime.datetime]
    can_delegate: bool
    can_accept: bool
    coi_declaration_text: str
    delegation_candidates: list["ContributionDelegationCandidate"]
    reopening: Union["StepContributionReopening", None]
    approvals: list["ContributionApproval"]
    can_approve: bool
    user_uuid: Union[None, UUID]
    user_full_name: Union[None, str]
    user_image: Union[None, str]
    answers: list["TechnicalAssessmentAnswer"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.step_contribution_reopening import StepContributionReopening
        from ..models.step_contribution_with_answers_recommended_limits_type_0 import (
            StepContributionWithAnswersRecommendedLimitsType0,
        )

        uuid = str(self.uuid)

        proposal_step_uuid = str(self.proposal_step_uuid)

        call_step_uuid = str(self.call_step_uuid)

        step_name = self.step_name

        is_per_offering = self.is_per_offering

        is_additional = self.is_additional

        is_picked = self.is_picked

        picked_at: Union[None, str]
        if isinstance(self.picked_at, datetime.datetime):
            picked_at = self.picked_at.isoformat()
        else:
            picked_at = self.picked_at

        picked_by_full_name: Union[None, str]
        picked_by_full_name = self.picked_by_full_name

        stands = self.stands

        can_pick = self.can_pick

        can_add_assessment = self.can_add_assessment

        requested_offering_uuid: Union[None, str]
        if isinstance(self.requested_offering_uuid, UUID):
            requested_offering_uuid = str(self.requested_offering_uuid)
        else:
            requested_offering_uuid = self.requested_offering_uuid

        offering_uuid: Union[None, str]
        if isinstance(self.offering_uuid, UUID):
            offering_uuid = str(self.offering_uuid)
        else:
            offering_uuid = self.offering_uuid

        offering_name: Union[None, str]
        offering_name = self.offering_name

        contributor_uuid: Union[None, str]
        if isinstance(self.contributor_uuid, UUID):
            contributor_uuid = str(self.contributor_uuid)
        else:
            contributor_uuid = self.contributor_uuid

        contributor_full_name: Union[None, str]
        contributor_full_name = self.contributor_full_name

        is_lead = self.is_lead

        status = self.status.value

        outcome = self.outcome

        conditions = self.conditions

        recommended_limits: Union[None, dict[str, Any]]
        if isinstance(self.recommended_limits, StepContributionWithAnswersRecommendedLimitsType0):
            recommended_limits = self.recommended_limits.to_dict()
        else:
            recommended_limits = self.recommended_limits

        recommendable_components: Union[None, list[str]]
        if isinstance(self.recommendable_components, list):
            recommendable_components = self.recommendable_components

        else:
            recommendable_components = self.recommendable_components

        comment = self.comment

        review_uuid: Union[None, str]
        if isinstance(self.review_uuid, UUID):
            review_uuid = str(self.review_uuid)
        else:
            review_uuid = self.review_uuid

        due_at: Union[None, str]
        if isinstance(self.due_at, datetime.datetime):
            due_at = self.due_at.isoformat()
        else:
            due_at = self.due_at

        step_deadline: Union[None, str]
        if isinstance(self.step_deadline, datetime.datetime):
            step_deadline = self.step_deadline.isoformat()
        else:
            step_deadline = self.step_deadline

        is_extended = self.is_extended

        submitted_at: Union[None, str]
        if isinstance(self.submitted_at, datetime.datetime):
            submitted_at = self.submitted_at.isoformat()
        else:
            submitted_at = self.submitted_at

        can_fill = self.can_fill

        checklist_completed = self.checklist_completed

        unanswered_required_count = self.unanswered_required_count

        delegate_uuid: Union[None, str]
        if isinstance(self.delegate_uuid, UUID):
            delegate_uuid = str(self.delegate_uuid)
        else:
            delegate_uuid = self.delegate_uuid

        delegate_full_name: Union[None, str]
        delegate_full_name = self.delegate_full_name

        delegated_at: Union[None, str]
        if isinstance(self.delegated_at, datetime.datetime):
            delegated_at = self.delegated_at.isoformat()
        else:
            delegated_at = self.delegated_at

        can_delegate = self.can_delegate

        can_accept = self.can_accept

        coi_declaration_text = self.coi_declaration_text

        delegation_candidates = []
        for delegation_candidates_item_data in self.delegation_candidates:
            delegation_candidates_item = delegation_candidates_item_data.to_dict()
            delegation_candidates.append(delegation_candidates_item)

        reopening: Union[None, dict[str, Any]]
        if isinstance(self.reopening, StepContributionReopening):
            reopening = self.reopening.to_dict()
        else:
            reopening = self.reopening

        approvals = []
        for approvals_item_data in self.approvals:
            approvals_item = approvals_item_data.to_dict()
            approvals.append(approvals_item)

        can_approve = self.can_approve

        user_uuid: Union[None, str]
        if isinstance(self.user_uuid, UUID):
            user_uuid = str(self.user_uuid)
        else:
            user_uuid = self.user_uuid

        user_full_name: Union[None, str]
        user_full_name = self.user_full_name

        user_image: Union[None, str]
        user_image = self.user_image

        answers = []
        for answers_item_data in self.answers:
            answers_item = answers_item_data.to_dict()
            answers.append(answers_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "proposal_step_uuid": proposal_step_uuid,
                "call_step_uuid": call_step_uuid,
                "step_name": step_name,
                "is_per_offering": is_per_offering,
                "is_additional": is_additional,
                "is_picked": is_picked,
                "picked_at": picked_at,
                "picked_by_full_name": picked_by_full_name,
                "stands": stands,
                "can_pick": can_pick,
                "can_add_assessment": can_add_assessment,
                "requested_offering_uuid": requested_offering_uuid,
                "offering_uuid": offering_uuid,
                "offering_name": offering_name,
                "contributor_uuid": contributor_uuid,
                "contributor_full_name": contributor_full_name,
                "is_lead": is_lead,
                "status": status,
                "outcome": outcome,
                "conditions": conditions,
                "recommended_limits": recommended_limits,
                "recommendable_components": recommendable_components,
                "comment": comment,
                "review_uuid": review_uuid,
                "due_at": due_at,
                "step_deadline": step_deadline,
                "is_extended": is_extended,
                "submitted_at": submitted_at,
                "can_fill": can_fill,
                "checklist_completed": checklist_completed,
                "unanswered_required_count": unanswered_required_count,
                "delegate_uuid": delegate_uuid,
                "delegate_full_name": delegate_full_name,
                "delegated_at": delegated_at,
                "can_delegate": can_delegate,
                "can_accept": can_accept,
                "coi_declaration_text": coi_declaration_text,
                "delegation_candidates": delegation_candidates,
                "reopening": reopening,
                "approvals": approvals,
                "can_approve": can_approve,
                "user_uuid": user_uuid,
                "user_full_name": user_full_name,
                "user_image": user_image,
                "answers": answers,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.contribution_approval import ContributionApproval
        from ..models.contribution_delegation_candidate import ContributionDelegationCandidate
        from ..models.step_contribution_reopening import StepContributionReopening
        from ..models.step_contribution_with_answers_recommended_limits_type_0 import (
            StepContributionWithAnswersRecommendedLimitsType0,
        )
        from ..models.technical_assessment_answer import TechnicalAssessmentAnswer

        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        proposal_step_uuid = UUID(d.pop("proposal_step_uuid"))

        call_step_uuid = UUID(d.pop("call_step_uuid"))

        step_name = d.pop("step_name")

        is_per_offering = d.pop("is_per_offering")

        is_additional = d.pop("is_additional")

        is_picked = d.pop("is_picked")

        def _parse_picked_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                picked_at_type_0 = isoparse(data)

                return picked_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        picked_at = _parse_picked_at(d.pop("picked_at"))

        def _parse_picked_by_full_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        picked_by_full_name = _parse_picked_by_full_name(d.pop("picked_by_full_name"))

        stands = d.pop("stands")

        can_pick = d.pop("can_pick")

        can_add_assessment = d.pop("can_add_assessment")

        def _parse_requested_offering_uuid(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                requested_offering_uuid_type_0 = UUID(data)

                return requested_offering_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        requested_offering_uuid = _parse_requested_offering_uuid(d.pop("requested_offering_uuid"))

        def _parse_offering_uuid(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                offering_uuid_type_0 = UUID(data)

                return offering_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        offering_uuid = _parse_offering_uuid(d.pop("offering_uuid"))

        def _parse_offering_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        offering_name = _parse_offering_name(d.pop("offering_name"))

        def _parse_contributor_uuid(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contributor_uuid_type_0 = UUID(data)

                return contributor_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        contributor_uuid = _parse_contributor_uuid(d.pop("contributor_uuid"))

        def _parse_contributor_full_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        contributor_full_name = _parse_contributor_full_name(d.pop("contributor_full_name"))

        is_lead = d.pop("is_lead")

        status = StepContributionStatus(d.pop("status"))

        outcome = d.pop("outcome")

        conditions = d.pop("conditions")

        def _parse_recommended_limits(data: object) -> Union["StepContributionWithAnswersRecommendedLimitsType0", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                recommended_limits_type_0 = StepContributionWithAnswersRecommendedLimitsType0.from_dict(data)

                return recommended_limits_type_0
            except:  # noqa: E722
                pass
            return cast(Union["StepContributionWithAnswersRecommendedLimitsType0", None], data)

        recommended_limits = _parse_recommended_limits(d.pop("recommended_limits"))

        def _parse_recommendable_components(data: object) -> Union[None, list[str]]:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                recommendable_components_type_0 = cast(list[str], data)

                return recommendable_components_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, list[str]], data)

        recommendable_components = _parse_recommendable_components(d.pop("recommendable_components"))

        comment = d.pop("comment")

        def _parse_review_uuid(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                review_uuid_type_0 = UUID(data)

                return review_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        review_uuid = _parse_review_uuid(d.pop("review_uuid"))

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

        def _parse_step_deadline(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                step_deadline_type_0 = isoparse(data)

                return step_deadline_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        step_deadline = _parse_step_deadline(d.pop("step_deadline"))

        is_extended = d.pop("is_extended")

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

        can_fill = d.pop("can_fill")

        checklist_completed = d.pop("checklist_completed")

        unanswered_required_count = d.pop("unanswered_required_count")

        def _parse_delegate_uuid(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delegate_uuid_type_0 = UUID(data)

                return delegate_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        delegate_uuid = _parse_delegate_uuid(d.pop("delegate_uuid"))

        def _parse_delegate_full_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        delegate_full_name = _parse_delegate_full_name(d.pop("delegate_full_name"))

        def _parse_delegated_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delegated_at_type_0 = isoparse(data)

                return delegated_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        delegated_at = _parse_delegated_at(d.pop("delegated_at"))

        can_delegate = d.pop("can_delegate")

        can_accept = d.pop("can_accept")

        coi_declaration_text = d.pop("coi_declaration_text")

        delegation_candidates = []
        _delegation_candidates = d.pop("delegation_candidates")
        for delegation_candidates_item_data in _delegation_candidates:
            delegation_candidates_item = ContributionDelegationCandidate.from_dict(delegation_candidates_item_data)

            delegation_candidates.append(delegation_candidates_item)

        def _parse_reopening(data: object) -> Union["StepContributionReopening", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reopening_type_1 = StepContributionReopening.from_dict(data)

                return reopening_type_1
            except:  # noqa: E722
                pass
            return cast(Union["StepContributionReopening", None], data)

        reopening = _parse_reopening(d.pop("reopening"))

        approvals = []
        _approvals = d.pop("approvals")
        for approvals_item_data in _approvals:
            approvals_item = ContributionApproval.from_dict(approvals_item_data)

            approvals.append(approvals_item)

        can_approve = d.pop("can_approve")

        def _parse_user_uuid(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                user_uuid_type_0 = UUID(data)

                return user_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        user_uuid = _parse_user_uuid(d.pop("user_uuid"))

        def _parse_user_full_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        user_full_name = _parse_user_full_name(d.pop("user_full_name"))

        def _parse_user_image(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        user_image = _parse_user_image(d.pop("user_image"))

        answers = []
        _answers = d.pop("answers")
        for answers_item_data in _answers:
            answers_item = TechnicalAssessmentAnswer.from_dict(answers_item_data)

            answers.append(answers_item)

        step_contribution_with_answers = cls(
            uuid=uuid,
            proposal_step_uuid=proposal_step_uuid,
            call_step_uuid=call_step_uuid,
            step_name=step_name,
            is_per_offering=is_per_offering,
            is_additional=is_additional,
            is_picked=is_picked,
            picked_at=picked_at,
            picked_by_full_name=picked_by_full_name,
            stands=stands,
            can_pick=can_pick,
            can_add_assessment=can_add_assessment,
            requested_offering_uuid=requested_offering_uuid,
            offering_uuid=offering_uuid,
            offering_name=offering_name,
            contributor_uuid=contributor_uuid,
            contributor_full_name=contributor_full_name,
            is_lead=is_lead,
            status=status,
            outcome=outcome,
            conditions=conditions,
            recommended_limits=recommended_limits,
            recommendable_components=recommendable_components,
            comment=comment,
            review_uuid=review_uuid,
            due_at=due_at,
            step_deadline=step_deadline,
            is_extended=is_extended,
            submitted_at=submitted_at,
            can_fill=can_fill,
            checklist_completed=checklist_completed,
            unanswered_required_count=unanswered_required_count,
            delegate_uuid=delegate_uuid,
            delegate_full_name=delegate_full_name,
            delegated_at=delegated_at,
            can_delegate=can_delegate,
            can_accept=can_accept,
            coi_declaration_text=coi_declaration_text,
            delegation_candidates=delegation_candidates,
            reopening=reopening,
            approvals=approvals,
            can_approve=can_approve,
            user_uuid=user_uuid,
            user_full_name=user_full_name,
            user_image=user_image,
            answers=answers,
        )

        step_contribution_with_answers.additional_properties = d
        return step_contribution_with_answers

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
