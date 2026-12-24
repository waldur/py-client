import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.blank_enum import BlankEnum
from ..models.call_states import CallStates
from ..models.proposal_review_state_enum import ProposalReviewStateEnum
from ..models.rejection_cause_enum import RejectionCauseEnum
from ..models.review_score_aggregation_enum import ReviewScoreAggregationEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.proposal_review_criteria_scores import ProposalReviewCriteriaScores
    from ..models.review_criterion import ReviewCriterion
    from ..models.review_scale import ReviewScale
    from ..models.step_contribution_reopening import StepContributionReopening


T = TypeVar("T", bound="ProposalReview")


@_attrs_define
class ProposalReview:
    """
    Attributes:
        url (Union[Unset, str]):
        uuid (Union[Unset, UUID]):
        proposal (Union[Unset, str]):
        proposal_name (Union[Unset, str]):
        proposal_uuid (Union[Unset, UUID]):
        proposal_slug (Union[Unset, str]):
        reviewer (Union[Unset, str]):
        reviewer_full_name (Union[Unset, str]):
        reviewer_email (Union[Unset, str]):
        reviewer_organization (Union[Unset, str]):
        reviewer_uuid (Union[Unset, UUID]):
        reviewer_image (Union[Unset, str]):
        anonymous_reviewer_name (Union[None, Unset, str]): Generate an anonymous reviewer identifier like 'Reviewer 1',
            'Reviewer 2'.
            Returns None if the review is not associated with a proposal.
        state (Union[Unset, ProposalReviewStateEnum]):
        rejection_cause (Union[BlankEnum, RejectionCauseEnum, Unset]): Why a rejected review was closed: declined by the
            reviewer, expired at its deadline, withdrawn when the reviewer joined the proposal team, or closed when the
            proposal was decided. Empty on reviews not rejected, and on those rejected before this was recorded.
        review_end_date (Union[None, Unset, datetime.datetime]): When the review is due, or None when nothing sets a
            deadline.

            The deadline of the step the review contributes to. A review whose
            step has none -- not started yet, or with no duration -- falls back
            to the round's review duration from its creation, as before steps had
            deadlines. A review created by accepting an assignment is also due no
            earlier than its assignment batch's deadline, so extending the batch
            deadline moves the deadline of the reviews accepted from it.

            A review reopened for its reviewer is due when it was reopened for,
            whatever its step's deadline was.
        summary_score (Union[None, Unset, float]): The review's overall score, on score_scale; null until rated. When
            the step has criteria, it is their weighted average, or on a call that sums them their weighted sum, up to
            summary_score_max.
        summary_score_max (Union[Unset, float]): The highest summary_score the review can have: the scale's highest
            score, times the number of criteria where they are summed.
        score_scale (Union[Unset, ReviewScale]):
        score_aggregation (Union[Unset, ReviewScoreAggregationEnum]):
        criteria (Union[Unset, list['ReviewCriterion']]): The criteria of the step the review is given in, each rated on
            score_scale in criteria_scores and weighted in the summary_score. Empty when the step has none, and the review
            is then rated by its summary_score alone.
        criteria_scores (Union[Unset, ProposalReviewCriteriaScores]): Score per criterion, on score_scale, keyed by
            criterion UUID. Writing it replaces the scores, and summary_score becomes their weighted average, rounded half
            up to the nearest score of the scale, or their weighted sum on a call that sums them.
        summary_public_comment (Union[Unset, str]):
        summary_private_comment (Union[Unset, str]):
        decline_reason (Union[Unset, str]): Why the reviewer sent the review back, as they gave it. For the call team
            only; empty when no reason was given, and on reviews that expired or were withdrawn.
        round_uuid (Union[Unset, UUID]):
        round_name (Union[Unset, str]):
        round_slug (Union[Unset, str]):
        round_cutoff_time (Union[None, Unset, datetime.datetime]): When submission closes. Empty: the round stays open
            until a call manager closes it.
        round_start_time (Union[Unset, datetime.datetime]):
        call_name (Union[Unset, str]):
        call_state (Union[Unset, CallStates]):
        call_uuid (Union[Unset, UUID]):
        call_slug (Union[Unset, str]):
        call_managing_organisation_uuid (Union[Unset, UUID]):
        comment_project_title (Union[None, Unset, str]):
        comment_project_summary (Union[None, Unset, str]):
        comment_project_description (Union[None, Unset, str]):
        comment_project_supporting_documentation (Union[None, Unset, str]):
        comment_resource_requests (Union[None, Unset, str]):
        comment_team (Union[None, Unset, str]):
        coi_confirmed (Union[Unset, bool]): Reviewer confirmed absence of conflict of interest with this proposal.
        coi_confirmed_at (Union[None, Unset, datetime.datetime]):
        coi_confirmation_required (Union[Unset, bool]):
        coi_declaration_text (Union[Unset, str]): The conflict-of-interest declaration the reviewer confirms: as
            confirmed once they did, else as worded now. Empty for the platform's standard declaration.
        submitted_at (Union[None, Unset, datetime.datetime]): When the reviewer submitted the review. Empty while it is
            not submitted, and for reviews submitted before this was recorded.
        reopening (Union['StepContributionReopening', None, Unset]): The latest time the call's managers reopened the
            review for its reviewer, with what is to change. Null when they never did, and for a reader not told of it: the
            applicant team, and the other reviewers. While it is being revised, whoever reads it as an input of their own
            step reads no scores or comments.
        created (Union[Unset, datetime.datetime]):
        modified (Union[Unset, datetime.datetime]):
    """

    url: Union[Unset, str] = UNSET
    uuid: Union[Unset, UUID] = UNSET
    proposal: Union[Unset, str] = UNSET
    proposal_name: Union[Unset, str] = UNSET
    proposal_uuid: Union[Unset, UUID] = UNSET
    proposal_slug: Union[Unset, str] = UNSET
    reviewer: Union[Unset, str] = UNSET
    reviewer_full_name: Union[Unset, str] = UNSET
    reviewer_email: Union[Unset, str] = UNSET
    reviewer_organization: Union[Unset, str] = UNSET
    reviewer_uuid: Union[Unset, UUID] = UNSET
    reviewer_image: Union[Unset, str] = UNSET
    anonymous_reviewer_name: Union[None, Unset, str] = UNSET
    state: Union[Unset, ProposalReviewStateEnum] = UNSET
    rejection_cause: Union[BlankEnum, RejectionCauseEnum, Unset] = UNSET
    review_end_date: Union[None, Unset, datetime.datetime] = UNSET
    summary_score: Union[None, Unset, float] = UNSET
    summary_score_max: Union[Unset, float] = UNSET
    score_scale: Union[Unset, "ReviewScale"] = UNSET
    score_aggregation: Union[Unset, ReviewScoreAggregationEnum] = UNSET
    criteria: Union[Unset, list["ReviewCriterion"]] = UNSET
    criteria_scores: Union[Unset, "ProposalReviewCriteriaScores"] = UNSET
    summary_public_comment: Union[Unset, str] = UNSET
    summary_private_comment: Union[Unset, str] = UNSET
    decline_reason: Union[Unset, str] = UNSET
    round_uuid: Union[Unset, UUID] = UNSET
    round_name: Union[Unset, str] = UNSET
    round_slug: Union[Unset, str] = UNSET
    round_cutoff_time: Union[None, Unset, datetime.datetime] = UNSET
    round_start_time: Union[Unset, datetime.datetime] = UNSET
    call_name: Union[Unset, str] = UNSET
    call_state: Union[Unset, CallStates] = UNSET
    call_uuid: Union[Unset, UUID] = UNSET
    call_slug: Union[Unset, str] = UNSET
    call_managing_organisation_uuid: Union[Unset, UUID] = UNSET
    comment_project_title: Union[None, Unset, str] = UNSET
    comment_project_summary: Union[None, Unset, str] = UNSET
    comment_project_description: Union[None, Unset, str] = UNSET
    comment_project_supporting_documentation: Union[None, Unset, str] = UNSET
    comment_resource_requests: Union[None, Unset, str] = UNSET
    comment_team: Union[None, Unset, str] = UNSET
    coi_confirmed: Union[Unset, bool] = UNSET
    coi_confirmed_at: Union[None, Unset, datetime.datetime] = UNSET
    coi_confirmation_required: Union[Unset, bool] = UNSET
    coi_declaration_text: Union[Unset, str] = UNSET
    submitted_at: Union[None, Unset, datetime.datetime] = UNSET
    reopening: Union["StepContributionReopening", None, Unset] = UNSET
    created: Union[Unset, datetime.datetime] = UNSET
    modified: Union[Unset, datetime.datetime] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.step_contribution_reopening import StepContributionReopening

        url = self.url

        uuid: Union[Unset, str] = UNSET
        if not isinstance(self.uuid, Unset):
            uuid = str(self.uuid)

        proposal = self.proposal

        proposal_name = self.proposal_name

        proposal_uuid: Union[Unset, str] = UNSET
        if not isinstance(self.proposal_uuid, Unset):
            proposal_uuid = str(self.proposal_uuid)

        proposal_slug = self.proposal_slug

        reviewer = self.reviewer

        reviewer_full_name = self.reviewer_full_name

        reviewer_email = self.reviewer_email

        reviewer_organization = self.reviewer_organization

        reviewer_uuid: Union[Unset, str] = UNSET
        if not isinstance(self.reviewer_uuid, Unset):
            reviewer_uuid = str(self.reviewer_uuid)

        reviewer_image = self.reviewer_image

        anonymous_reviewer_name: Union[None, Unset, str]
        if isinstance(self.anonymous_reviewer_name, Unset):
            anonymous_reviewer_name = UNSET
        else:
            anonymous_reviewer_name = self.anonymous_reviewer_name

        state: Union[Unset, str] = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        rejection_cause: Union[Unset, str]
        if isinstance(self.rejection_cause, Unset):
            rejection_cause = UNSET
        elif isinstance(self.rejection_cause, RejectionCauseEnum):
            rejection_cause = self.rejection_cause.value
        else:
            rejection_cause = self.rejection_cause.value

        review_end_date: Union[None, Unset, str]
        if isinstance(self.review_end_date, Unset):
            review_end_date = UNSET
        elif isinstance(self.review_end_date, datetime.datetime):
            review_end_date = self.review_end_date.isoformat()
        else:
            review_end_date = self.review_end_date

        summary_score: Union[None, Unset, float]
        if isinstance(self.summary_score, Unset):
            summary_score = UNSET
        else:
            summary_score = self.summary_score

        summary_score_max = self.summary_score_max

        score_scale: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.score_scale, Unset):
            score_scale = self.score_scale.to_dict()

        score_aggregation: Union[Unset, str] = UNSET
        if not isinstance(self.score_aggregation, Unset):
            score_aggregation = self.score_aggregation.value

        criteria: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.criteria, Unset):
            criteria = []
            for criteria_item_data in self.criteria:
                criteria_item = criteria_item_data.to_dict()
                criteria.append(criteria_item)

        criteria_scores: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.criteria_scores, Unset):
            criteria_scores = self.criteria_scores.to_dict()

        summary_public_comment = self.summary_public_comment

        summary_private_comment = self.summary_private_comment

        decline_reason = self.decline_reason

        round_uuid: Union[Unset, str] = UNSET
        if not isinstance(self.round_uuid, Unset):
            round_uuid = str(self.round_uuid)

        round_name = self.round_name

        round_slug = self.round_slug

        round_cutoff_time: Union[None, Unset, str]
        if isinstance(self.round_cutoff_time, Unset):
            round_cutoff_time = UNSET
        elif isinstance(self.round_cutoff_time, datetime.datetime):
            round_cutoff_time = self.round_cutoff_time.isoformat()
        else:
            round_cutoff_time = self.round_cutoff_time

        round_start_time: Union[Unset, str] = UNSET
        if not isinstance(self.round_start_time, Unset):
            round_start_time = self.round_start_time.isoformat()

        call_name = self.call_name

        call_state: Union[Unset, str] = UNSET
        if not isinstance(self.call_state, Unset):
            call_state = self.call_state.value

        call_uuid: Union[Unset, str] = UNSET
        if not isinstance(self.call_uuid, Unset):
            call_uuid = str(self.call_uuid)

        call_slug = self.call_slug

        call_managing_organisation_uuid: Union[Unset, str] = UNSET
        if not isinstance(self.call_managing_organisation_uuid, Unset):
            call_managing_organisation_uuid = str(self.call_managing_organisation_uuid)

        comment_project_title: Union[None, Unset, str]
        if isinstance(self.comment_project_title, Unset):
            comment_project_title = UNSET
        else:
            comment_project_title = self.comment_project_title

        comment_project_summary: Union[None, Unset, str]
        if isinstance(self.comment_project_summary, Unset):
            comment_project_summary = UNSET
        else:
            comment_project_summary = self.comment_project_summary

        comment_project_description: Union[None, Unset, str]
        if isinstance(self.comment_project_description, Unset):
            comment_project_description = UNSET
        else:
            comment_project_description = self.comment_project_description

        comment_project_supporting_documentation: Union[None, Unset, str]
        if isinstance(self.comment_project_supporting_documentation, Unset):
            comment_project_supporting_documentation = UNSET
        else:
            comment_project_supporting_documentation = self.comment_project_supporting_documentation

        comment_resource_requests: Union[None, Unset, str]
        if isinstance(self.comment_resource_requests, Unset):
            comment_resource_requests = UNSET
        else:
            comment_resource_requests = self.comment_resource_requests

        comment_team: Union[None, Unset, str]
        if isinstance(self.comment_team, Unset):
            comment_team = UNSET
        else:
            comment_team = self.comment_team

        coi_confirmed = self.coi_confirmed

        coi_confirmed_at: Union[None, Unset, str]
        if isinstance(self.coi_confirmed_at, Unset):
            coi_confirmed_at = UNSET
        elif isinstance(self.coi_confirmed_at, datetime.datetime):
            coi_confirmed_at = self.coi_confirmed_at.isoformat()
        else:
            coi_confirmed_at = self.coi_confirmed_at

        coi_confirmation_required = self.coi_confirmation_required

        coi_declaration_text = self.coi_declaration_text

        submitted_at: Union[None, Unset, str]
        if isinstance(self.submitted_at, Unset):
            submitted_at = UNSET
        elif isinstance(self.submitted_at, datetime.datetime):
            submitted_at = self.submitted_at.isoformat()
        else:
            submitted_at = self.submitted_at

        reopening: Union[None, Unset, dict[str, Any]]
        if isinstance(self.reopening, Unset):
            reopening = UNSET
        elif isinstance(self.reopening, StepContributionReopening):
            reopening = self.reopening.to_dict()
        else:
            reopening = self.reopening

        created: Union[Unset, str] = UNSET
        if not isinstance(self.created, Unset):
            created = self.created.isoformat()

        modified: Union[Unset, str] = UNSET
        if not isinstance(self.modified, Unset):
            modified = self.modified.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if url is not UNSET:
            field_dict["url"] = url
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if proposal is not UNSET:
            field_dict["proposal"] = proposal
        if proposal_name is not UNSET:
            field_dict["proposal_name"] = proposal_name
        if proposal_uuid is not UNSET:
            field_dict["proposal_uuid"] = proposal_uuid
        if proposal_slug is not UNSET:
            field_dict["proposal_slug"] = proposal_slug
        if reviewer is not UNSET:
            field_dict["reviewer"] = reviewer
        if reviewer_full_name is not UNSET:
            field_dict["reviewer_full_name"] = reviewer_full_name
        if reviewer_email is not UNSET:
            field_dict["reviewer_email"] = reviewer_email
        if reviewer_organization is not UNSET:
            field_dict["reviewer_organization"] = reviewer_organization
        if reviewer_uuid is not UNSET:
            field_dict["reviewer_uuid"] = reviewer_uuid
        if reviewer_image is not UNSET:
            field_dict["reviewer_image"] = reviewer_image
        if anonymous_reviewer_name is not UNSET:
            field_dict["anonymous_reviewer_name"] = anonymous_reviewer_name
        if state is not UNSET:
            field_dict["state"] = state
        if rejection_cause is not UNSET:
            field_dict["rejection_cause"] = rejection_cause
        if review_end_date is not UNSET:
            field_dict["review_end_date"] = review_end_date
        if summary_score is not UNSET:
            field_dict["summary_score"] = summary_score
        if summary_score_max is not UNSET:
            field_dict["summary_score_max"] = summary_score_max
        if score_scale is not UNSET:
            field_dict["score_scale"] = score_scale
        if score_aggregation is not UNSET:
            field_dict["score_aggregation"] = score_aggregation
        if criteria is not UNSET:
            field_dict["criteria"] = criteria
        if criteria_scores is not UNSET:
            field_dict["criteria_scores"] = criteria_scores
        if summary_public_comment is not UNSET:
            field_dict["summary_public_comment"] = summary_public_comment
        if summary_private_comment is not UNSET:
            field_dict["summary_private_comment"] = summary_private_comment
        if decline_reason is not UNSET:
            field_dict["decline_reason"] = decline_reason
        if round_uuid is not UNSET:
            field_dict["round_uuid"] = round_uuid
        if round_name is not UNSET:
            field_dict["round_name"] = round_name
        if round_slug is not UNSET:
            field_dict["round_slug"] = round_slug
        if round_cutoff_time is not UNSET:
            field_dict["round_cutoff_time"] = round_cutoff_time
        if round_start_time is not UNSET:
            field_dict["round_start_time"] = round_start_time
        if call_name is not UNSET:
            field_dict["call_name"] = call_name
        if call_state is not UNSET:
            field_dict["call_state"] = call_state
        if call_uuid is not UNSET:
            field_dict["call_uuid"] = call_uuid
        if call_slug is not UNSET:
            field_dict["call_slug"] = call_slug
        if call_managing_organisation_uuid is not UNSET:
            field_dict["call_managing_organisation_uuid"] = call_managing_organisation_uuid
        if comment_project_title is not UNSET:
            field_dict["comment_project_title"] = comment_project_title
        if comment_project_summary is not UNSET:
            field_dict["comment_project_summary"] = comment_project_summary
        if comment_project_description is not UNSET:
            field_dict["comment_project_description"] = comment_project_description
        if comment_project_supporting_documentation is not UNSET:
            field_dict["comment_project_supporting_documentation"] = comment_project_supporting_documentation
        if comment_resource_requests is not UNSET:
            field_dict["comment_resource_requests"] = comment_resource_requests
        if comment_team is not UNSET:
            field_dict["comment_team"] = comment_team
        if coi_confirmed is not UNSET:
            field_dict["coi_confirmed"] = coi_confirmed
        if coi_confirmed_at is not UNSET:
            field_dict["coi_confirmed_at"] = coi_confirmed_at
        if coi_confirmation_required is not UNSET:
            field_dict["coi_confirmation_required"] = coi_confirmation_required
        if coi_declaration_text is not UNSET:
            field_dict["coi_declaration_text"] = coi_declaration_text
        if submitted_at is not UNSET:
            field_dict["submitted_at"] = submitted_at
        if reopening is not UNSET:
            field_dict["reopening"] = reopening
        if created is not UNSET:
            field_dict["created"] = created
        if modified is not UNSET:
            field_dict["modified"] = modified

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.proposal_review_criteria_scores import ProposalReviewCriteriaScores
        from ..models.review_criterion import ReviewCriterion
        from ..models.review_scale import ReviewScale
        from ..models.step_contribution_reopening import StepContributionReopening

        d = dict(src_dict)
        url = d.pop("url", UNSET)

        _uuid = d.pop("uuid", UNSET)
        uuid: Union[Unset, UUID]
        if isinstance(_uuid, Unset):
            uuid = UNSET
        else:
            uuid = UUID(_uuid)

        proposal = d.pop("proposal", UNSET)

        proposal_name = d.pop("proposal_name", UNSET)

        _proposal_uuid = d.pop("proposal_uuid", UNSET)
        proposal_uuid: Union[Unset, UUID]
        if isinstance(_proposal_uuid, Unset):
            proposal_uuid = UNSET
        else:
            proposal_uuid = UUID(_proposal_uuid)

        proposal_slug = d.pop("proposal_slug", UNSET)

        reviewer = d.pop("reviewer", UNSET)

        reviewer_full_name = d.pop("reviewer_full_name", UNSET)

        reviewer_email = d.pop("reviewer_email", UNSET)

        reviewer_organization = d.pop("reviewer_organization", UNSET)

        _reviewer_uuid = d.pop("reviewer_uuid", UNSET)
        reviewer_uuid: Union[Unset, UUID]
        if isinstance(_reviewer_uuid, Unset):
            reviewer_uuid = UNSET
        else:
            reviewer_uuid = UUID(_reviewer_uuid)

        reviewer_image = d.pop("reviewer_image", UNSET)

        def _parse_anonymous_reviewer_name(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        anonymous_reviewer_name = _parse_anonymous_reviewer_name(d.pop("anonymous_reviewer_name", UNSET))

        _state = d.pop("state", UNSET)
        state: Union[Unset, ProposalReviewStateEnum]
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = ProposalReviewStateEnum(_state)

        def _parse_rejection_cause(data: object) -> Union[BlankEnum, RejectionCauseEnum, Unset]:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                rejection_cause_type_0 = RejectionCauseEnum(data)

                return rejection_cause_type_0
            except:  # noqa: E722
                pass
            if not isinstance(data, str):
                raise TypeError()
            rejection_cause_type_1 = BlankEnum(data)

            return rejection_cause_type_1

        rejection_cause = _parse_rejection_cause(d.pop("rejection_cause", UNSET))

        def _parse_review_end_date(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                review_end_date_type_0 = isoparse(data)

                return review_end_date_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        review_end_date = _parse_review_end_date(d.pop("review_end_date", UNSET))

        def _parse_summary_score(data: object) -> Union[None, Unset, float]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, float], data)

        summary_score = _parse_summary_score(d.pop("summary_score", UNSET))

        summary_score_max = d.pop("summary_score_max", UNSET)

        _score_scale = d.pop("score_scale", UNSET)
        score_scale: Union[Unset, ReviewScale]
        if isinstance(_score_scale, Unset):
            score_scale = UNSET
        else:
            score_scale = ReviewScale.from_dict(_score_scale)

        _score_aggregation = d.pop("score_aggregation", UNSET)
        score_aggregation: Union[Unset, ReviewScoreAggregationEnum]
        if isinstance(_score_aggregation, Unset):
            score_aggregation = UNSET
        else:
            score_aggregation = ReviewScoreAggregationEnum(_score_aggregation)

        criteria = []
        _criteria = d.pop("criteria", UNSET)
        for criteria_item_data in _criteria or []:
            criteria_item = ReviewCriterion.from_dict(criteria_item_data)

            criteria.append(criteria_item)

        _criteria_scores = d.pop("criteria_scores", UNSET)
        criteria_scores: Union[Unset, ProposalReviewCriteriaScores]
        if isinstance(_criteria_scores, Unset):
            criteria_scores = UNSET
        else:
            criteria_scores = ProposalReviewCriteriaScores.from_dict(_criteria_scores)

        summary_public_comment = d.pop("summary_public_comment", UNSET)

        summary_private_comment = d.pop("summary_private_comment", UNSET)

        decline_reason = d.pop("decline_reason", UNSET)

        _round_uuid = d.pop("round_uuid", UNSET)
        round_uuid: Union[Unset, UUID]
        if isinstance(_round_uuid, Unset):
            round_uuid = UNSET
        else:
            round_uuid = UUID(_round_uuid)

        round_name = d.pop("round_name", UNSET)

        round_slug = d.pop("round_slug", UNSET)

        def _parse_round_cutoff_time(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                round_cutoff_time_type_0 = isoparse(data)

                return round_cutoff_time_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        round_cutoff_time = _parse_round_cutoff_time(d.pop("round_cutoff_time", UNSET))

        _round_start_time = d.pop("round_start_time", UNSET)
        round_start_time: Union[Unset, datetime.datetime]
        if isinstance(_round_start_time, Unset):
            round_start_time = UNSET
        else:
            round_start_time = isoparse(_round_start_time)

        call_name = d.pop("call_name", UNSET)

        _call_state = d.pop("call_state", UNSET)
        call_state: Union[Unset, CallStates]
        if isinstance(_call_state, Unset):
            call_state = UNSET
        else:
            call_state = CallStates(_call_state)

        _call_uuid = d.pop("call_uuid", UNSET)
        call_uuid: Union[Unset, UUID]
        if isinstance(_call_uuid, Unset):
            call_uuid = UNSET
        else:
            call_uuid = UUID(_call_uuid)

        call_slug = d.pop("call_slug", UNSET)

        _call_managing_organisation_uuid = d.pop("call_managing_organisation_uuid", UNSET)
        call_managing_organisation_uuid: Union[Unset, UUID]
        if isinstance(_call_managing_organisation_uuid, Unset):
            call_managing_organisation_uuid = UNSET
        else:
            call_managing_organisation_uuid = UUID(_call_managing_organisation_uuid)

        def _parse_comment_project_title(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        comment_project_title = _parse_comment_project_title(d.pop("comment_project_title", UNSET))

        def _parse_comment_project_summary(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        comment_project_summary = _parse_comment_project_summary(d.pop("comment_project_summary", UNSET))

        def _parse_comment_project_description(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        comment_project_description = _parse_comment_project_description(d.pop("comment_project_description", UNSET))

        def _parse_comment_project_supporting_documentation(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        comment_project_supporting_documentation = _parse_comment_project_supporting_documentation(
            d.pop("comment_project_supporting_documentation", UNSET)
        )

        def _parse_comment_resource_requests(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        comment_resource_requests = _parse_comment_resource_requests(d.pop("comment_resource_requests", UNSET))

        def _parse_comment_team(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        comment_team = _parse_comment_team(d.pop("comment_team", UNSET))

        coi_confirmed = d.pop("coi_confirmed", UNSET)

        def _parse_coi_confirmed_at(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                coi_confirmed_at_type_0 = isoparse(data)

                return coi_confirmed_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        coi_confirmed_at = _parse_coi_confirmed_at(d.pop("coi_confirmed_at", UNSET))

        coi_confirmation_required = d.pop("coi_confirmation_required", UNSET)

        coi_declaration_text = d.pop("coi_declaration_text", UNSET)

        def _parse_submitted_at(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                submitted_at_type_0 = isoparse(data)

                return submitted_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        submitted_at = _parse_submitted_at(d.pop("submitted_at", UNSET))

        def _parse_reopening(data: object) -> Union["StepContributionReopening", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reopening_type_1 = StepContributionReopening.from_dict(data)

                return reopening_type_1
            except:  # noqa: E722
                pass
            return cast(Union["StepContributionReopening", None, Unset], data)

        reopening = _parse_reopening(d.pop("reopening", UNSET))

        _created = d.pop("created", UNSET)
        created: Union[Unset, datetime.datetime]
        if isinstance(_created, Unset):
            created = UNSET
        else:
            created = isoparse(_created)

        _modified = d.pop("modified", UNSET)
        modified: Union[Unset, datetime.datetime]
        if isinstance(_modified, Unset):
            modified = UNSET
        else:
            modified = isoparse(_modified)

        proposal_review = cls(
            url=url,
            uuid=uuid,
            proposal=proposal,
            proposal_name=proposal_name,
            proposal_uuid=proposal_uuid,
            proposal_slug=proposal_slug,
            reviewer=reviewer,
            reviewer_full_name=reviewer_full_name,
            reviewer_email=reviewer_email,
            reviewer_organization=reviewer_organization,
            reviewer_uuid=reviewer_uuid,
            reviewer_image=reviewer_image,
            anonymous_reviewer_name=anonymous_reviewer_name,
            state=state,
            rejection_cause=rejection_cause,
            review_end_date=review_end_date,
            summary_score=summary_score,
            summary_score_max=summary_score_max,
            score_scale=score_scale,
            score_aggregation=score_aggregation,
            criteria=criteria,
            criteria_scores=criteria_scores,
            summary_public_comment=summary_public_comment,
            summary_private_comment=summary_private_comment,
            decline_reason=decline_reason,
            round_uuid=round_uuid,
            round_name=round_name,
            round_slug=round_slug,
            round_cutoff_time=round_cutoff_time,
            round_start_time=round_start_time,
            call_name=call_name,
            call_state=call_state,
            call_uuid=call_uuid,
            call_slug=call_slug,
            call_managing_organisation_uuid=call_managing_organisation_uuid,
            comment_project_title=comment_project_title,
            comment_project_summary=comment_project_summary,
            comment_project_description=comment_project_description,
            comment_project_supporting_documentation=comment_project_supporting_documentation,
            comment_resource_requests=comment_resource_requests,
            comment_team=comment_team,
            coi_confirmed=coi_confirmed,
            coi_confirmed_at=coi_confirmed_at,
            coi_confirmation_required=coi_confirmation_required,
            coi_declaration_text=coi_declaration_text,
            submitted_at=submitted_at,
            reopening=reopening,
            created=created,
            modified=modified,
        )

        proposal_review.additional_properties = d
        return proposal_review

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
