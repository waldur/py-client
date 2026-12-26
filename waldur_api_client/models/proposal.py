import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.blank_enum import BlankEnum
from ..models.call_states import CallStates
from ..models.gender_enum import GenderEnum
from ..models.oecd_fos_2007_code_enum import OecdFos2007CodeEnum
from ..models.post_award_status_enum import PostAwardStatusEnum
from ..models.proposal_states import ProposalStates
from ..models.workflow_phase_enum import WorkflowPhaseEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.nested_round import NestedRound
    from ..models.offering_team_provider import OfferingTeamProvider
    from ..models.proposal_can_submit_response import ProposalCanSubmitResponse
    from ..models.proposal_change_request import ProposalChangeRequest
    from ..models.proposal_compliance_status import ProposalComplianceStatus
    from ..models.proposal_documentation import ProposalDocumentation
    from ..models.proposal_science_field import ProposalScienceField
    from ..models.proposal_status_label import ProposalStatusLabel
    from ..models.resubmitted_proposal import ResubmittedProposal


T = TypeVar("T", bound="Proposal")


@_attrs_define
class Proposal:
    """
    Attributes:
        uuid (Union[Unset, UUID]):
        url (Union[Unset, str]):
        slug (Union[Unset, str]):
        name (Union[Unset, str]):
        description (Union[Unset, str]):
        project_name (Union[Unset, str]):
        project_summary (Union[Unset, str]):
        contact_emails (Union[Unset, str]): Comma-separated email addresses copied on every mail to the applicant about
            the proposal, while its call asks for them (field_contact_emails).
        supporting_documentation (Union[Unset, list['ProposalDocumentation']]):
        state (Union[Unset, ProposalStates]):
        approved_by (Union[None, Unset, str]):
        created_by (Union[None, Unset, str]):
        created_by_name (Union[Unset, str]):
        created_by_uuid (Union[Unset, UUID]):
        applicant_username (Union[Unset, str]): Required. 128 characters or fewer. Lowercase letters, numbers and
            @/./+/-/_ characters
        applicant_full_name (Union[Unset, str]):
        applicant_first_name (Union[Unset, str]):
        applicant_last_name (Union[Unset, str]):
        applicant_email (Union[Unset, str]):
        applicant_registration_method (Union[Unset, str]): Indicates what registration method was used.
        applicant_phone_number (Union[Unset, str]):
        applicant_organization (Union[Unset, str]):
        applicant_organization_country (Union[Unset, str]):
        applicant_organization_type (Union[Unset, str]): SCHAC URN (e.g., urn:schac:homeOrganizationType:int:university)
        applicant_organization_registry_code (Union[Unset, str]): Company registration code of the user's organization,
            if known
        applicant_organization_vat_code (Union[Unset, str]): VAT code of the user's organization
        applicant_organization_address (Union[None, Unset, str]): Postal address of the user's organization
        applicant_job_title (Union[Unset, str]):
        applicant_affiliations (Union[Unset, list[str]]):
        applicant_gender (Union[BlankEnum, GenderEnum, None, Unset]): User's gender (male, female, or unknown)
        applicant_personal_title (Union[Unset, str]): Honorific title (Mr, Ms, Dr, Prof, etc.)
        applicant_place_of_birth (Union[Unset, str]):
        applicant_address (Union[Unset, str]):
        applicant_country_of_residence (Union[Unset, str]):
        applicant_nationality (Union[Unset, str]): Primary citizenship (ISO 3166-1 alpha-2 code)
        applicant_nationalities (Union[Unset, list[str]]):
        applicant_eduperson_assurance (Union[Unset, list[str]]):
        applicant_identity_source (Union[Unset, str]): Indicates what identity provider was used.
        applicant_civil_number (Union[None, Unset, str]):
        applicant_birth_date (Union[None, Unset, datetime.date]):
        applicant_active_isds (Union[Unset, list[str]]):
        project (Union[None, Unset, str]):
        round_ (Union[Unset, NestedRound]):
        call_uuid (Union[Unset, UUID]):
        call_name (Union[Unset, str]):
        call_state (Union[Unset, CallStates]):
        call_managing_organisation_uuid (Union[Unset, UUID]):
        call_adoption_required (Union[Unset, bool]): Whether the call's round results are adopted, after which a held
            decision can no longer be reopened.
        call_single_proposal_manager (Union[Unset, bool]): Whether giving someone the proposal manager role hands the
            proposal over to them.
        oecd_fos_2007_code (Union[BlankEnum, None, OecdFos2007CodeEnum, Unset]):
        oecd_fos_2007_label (Union[Unset, str]):
        science_fields (Union[Unset, list['ProposalScienceField']]): The research fields the proposal names, each a
            science sub-domain with a share, in the applicant's order.
        panel_uuid (Union[None, UUID, Unset]): The call panel evaluating the proposal. Null for whoever may not see who
            evaluates it, the applicant team always.
        panel_name (Union[None, Unset, str]): The name of the call panel, as panel_uuid is shown.
        evaluation_track (Union[None, Unset, str]): Key of the evaluation track the proposal takes; null before it has
            one, and for whoever may not know it, the applicant team always.
        evaluation_track_name (Union[None, Unset, str]): The name of the evaluation track, as evaluation_track is shown.
        resubmission_of (Union['ResubmittedProposal', None, Unset]): The earlier proposal the applicant says this one
            resubmits. For the applicant team and those managing the call; null for its evaluators.
        resubmission_confirmed_at (Union[None, Unset, datetime.datetime]): When the call's managers confirmed the
            resubmission; null before, and for whoever does not read resubmission_of.
        resubmission_reviewable (Union[Unset, bool]): Whether the caller may confirm or clear the resubmission now.
            False in a list.
        allocation_comment (Union[None, Unset, str]):
        created (Union[Unset, datetime.datetime]):
        submitted_at (Union[None, Unset, datetime.datetime]): When the proposal left draft. Null for proposals submitted
            before this field existed: their submission was never recorded and the only proxy, the first workflow step
            instance, was backfilled by migration for the oldest of them — so it is left empty rather than filled with a
            date that reads as fact.
        compliance_status (Union['ProposalComplianceStatus', None, Unset]):
        can_submit (Union[Unset, ProposalCanSubmitResponse]):
        awaiting_manual_advance (Union[Unset, bool]):
        decision_held (Union[None, Unset, bool]):
        open_change_requests (Union[Unset, list['ProposalChangeRequest']]): The changes asked of the applicant and not
            yet submitted, earliest first: several steps of a stage may each ask at once. Each says what to change and which
            parts it unlocks meanwhile; the applicant may edit every part any of them unlocks, and submits them all at once.
            For the applicant team and those overseeing the call; empty otherwise.
        reads_own_offerings_only (Union[Unset, bool]): Whether the caller reads the proposal only as the provider of
            some of the offerings it requests: its requested resources, award, assessments and extensions then show only
            their own offerings' part.
        offering_team_providers (Union[Unset, list['OfferingTeamProvider']]): The providers whose offering requested by
            the proposal the caller holds a role on -- its managers, or someone its part of a step can be handed to: each
            opens the proposal as that offering's team. Empty for everyone else.
        offering_team_views (Union[Unset, list['OfferingTeamProvider']]): The providers whose offering team's view of
            the proposal the caller may open: those of ``offering_team_providers``, and for staff and support, who look into
            any provider, every provider whose offering the proposal requests. Empty for everyone else.
        workflow_step (Union[None, Unset, str]): Key of the call step the proposal stands in.
        status_labels (Union[Unset, list['ProposalStatusLabel']]): What the call configured the caller's dashboard to
            call the proposal's current stage: one label per step of the stage that has one for the caller (several when the
            stage runs steps side by side). Empty when nothing is configured, so the state stands.
        requested_duration_months (Union[None, Unset, int]): The project length the applicant chose from the call's
            allowed_duration_months. Written through update_project_details.
        awarded_duration_months (Union[None, Unset, int]): The project length the award grants, in months. Null for
            whoever may not read the award yet, as the awarded resources.
        completed_at (Union[None, Unset, datetime.datetime]): When the project was completed: its final report accepted.
        post_award_status (Union[None, PostAwardStatusEnum, Unset]): Where an accepted proposal's extension request or
            final report stands. Null before acceptance, without post-award work, and for whoever may not read the award.
        open_run_uuid (Union[None, UUID, Unset]): The open extension request or final report, if any.
        open_run_phase (Union[None, Unset, WorkflowPhaseEnum]):
        extension_requestable_until (Union[None, Unset, datetime.date]): The last day an extension can be requested;
            null when the call takes no extension requests or the project has no end date.
        final_report_openable (Union[Unset, bool]): Whether the final report can be opened now: the proposal is accepted
            with a project, not completed, has no open extension request or final report, and its call has final report
            steps. Who may open it is decided by the action itself.
    """

    uuid: Union[Unset, UUID] = UNSET
    url: Union[Unset, str] = UNSET
    slug: Union[Unset, str] = UNSET
    name: Union[Unset, str] = UNSET
    description: Union[Unset, str] = UNSET
    project_name: Union[Unset, str] = UNSET
    project_summary: Union[Unset, str] = UNSET
    contact_emails: Union[Unset, str] = UNSET
    supporting_documentation: Union[Unset, list["ProposalDocumentation"]] = UNSET
    state: Union[Unset, ProposalStates] = UNSET
    approved_by: Union[None, Unset, str] = UNSET
    created_by: Union[None, Unset, str] = UNSET
    created_by_name: Union[Unset, str] = UNSET
    created_by_uuid: Union[Unset, UUID] = UNSET
    applicant_username: Union[Unset, str] = UNSET
    applicant_full_name: Union[Unset, str] = UNSET
    applicant_first_name: Union[Unset, str] = UNSET
    applicant_last_name: Union[Unset, str] = UNSET
    applicant_email: Union[Unset, str] = UNSET
    applicant_registration_method: Union[Unset, str] = UNSET
    applicant_phone_number: Union[Unset, str] = UNSET
    applicant_organization: Union[Unset, str] = UNSET
    applicant_organization_country: Union[Unset, str] = UNSET
    applicant_organization_type: Union[Unset, str] = UNSET
    applicant_organization_registry_code: Union[Unset, str] = UNSET
    applicant_organization_vat_code: Union[Unset, str] = UNSET
    applicant_organization_address: Union[None, Unset, str] = UNSET
    applicant_job_title: Union[Unset, str] = UNSET
    applicant_affiliations: Union[Unset, list[str]] = UNSET
    applicant_gender: Union[BlankEnum, GenderEnum, None, Unset] = UNSET
    applicant_personal_title: Union[Unset, str] = UNSET
    applicant_place_of_birth: Union[Unset, str] = UNSET
    applicant_address: Union[Unset, str] = UNSET
    applicant_country_of_residence: Union[Unset, str] = UNSET
    applicant_nationality: Union[Unset, str] = UNSET
    applicant_nationalities: Union[Unset, list[str]] = UNSET
    applicant_eduperson_assurance: Union[Unset, list[str]] = UNSET
    applicant_identity_source: Union[Unset, str] = UNSET
    applicant_civil_number: Union[None, Unset, str] = UNSET
    applicant_birth_date: Union[None, Unset, datetime.date] = UNSET
    applicant_active_isds: Union[Unset, list[str]] = UNSET
    project: Union[None, Unset, str] = UNSET
    round_: Union[Unset, "NestedRound"] = UNSET
    call_uuid: Union[Unset, UUID] = UNSET
    call_name: Union[Unset, str] = UNSET
    call_state: Union[Unset, CallStates] = UNSET
    call_managing_organisation_uuid: Union[Unset, UUID] = UNSET
    call_adoption_required: Union[Unset, bool] = UNSET
    call_single_proposal_manager: Union[Unset, bool] = UNSET
    oecd_fos_2007_code: Union[BlankEnum, None, OecdFos2007CodeEnum, Unset] = UNSET
    oecd_fos_2007_label: Union[Unset, str] = UNSET
    science_fields: Union[Unset, list["ProposalScienceField"]] = UNSET
    panel_uuid: Union[None, UUID, Unset] = UNSET
    panel_name: Union[None, Unset, str] = UNSET
    evaluation_track: Union[None, Unset, str] = UNSET
    evaluation_track_name: Union[None, Unset, str] = UNSET
    resubmission_of: Union["ResubmittedProposal", None, Unset] = UNSET
    resubmission_confirmed_at: Union[None, Unset, datetime.datetime] = UNSET
    resubmission_reviewable: Union[Unset, bool] = UNSET
    allocation_comment: Union[None, Unset, str] = UNSET
    created: Union[Unset, datetime.datetime] = UNSET
    submitted_at: Union[None, Unset, datetime.datetime] = UNSET
    compliance_status: Union["ProposalComplianceStatus", None, Unset] = UNSET
    can_submit: Union[Unset, "ProposalCanSubmitResponse"] = UNSET
    awaiting_manual_advance: Union[Unset, bool] = UNSET
    decision_held: Union[None, Unset, bool] = UNSET
    open_change_requests: Union[Unset, list["ProposalChangeRequest"]] = UNSET
    reads_own_offerings_only: Union[Unset, bool] = UNSET
    offering_team_providers: Union[Unset, list["OfferingTeamProvider"]] = UNSET
    offering_team_views: Union[Unset, list["OfferingTeamProvider"]] = UNSET
    workflow_step: Union[None, Unset, str] = UNSET
    status_labels: Union[Unset, list["ProposalStatusLabel"]] = UNSET
    requested_duration_months: Union[None, Unset, int] = UNSET
    awarded_duration_months: Union[None, Unset, int] = UNSET
    completed_at: Union[None, Unset, datetime.datetime] = UNSET
    post_award_status: Union[None, PostAwardStatusEnum, Unset] = UNSET
    open_run_uuid: Union[None, UUID, Unset] = UNSET
    open_run_phase: Union[None, Unset, WorkflowPhaseEnum] = UNSET
    extension_requestable_until: Union[None, Unset, datetime.date] = UNSET
    final_report_openable: Union[Unset, bool] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.proposal_compliance_status import ProposalComplianceStatus
        from ..models.resubmitted_proposal import ResubmittedProposal

        uuid: Union[Unset, str] = UNSET
        if not isinstance(self.uuid, Unset):
            uuid = str(self.uuid)

        url = self.url

        slug = self.slug

        name = self.name

        description = self.description

        project_name = self.project_name

        project_summary = self.project_summary

        contact_emails = self.contact_emails

        supporting_documentation: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.supporting_documentation, Unset):
            supporting_documentation = []
            for supporting_documentation_item_data in self.supporting_documentation:
                supporting_documentation_item = supporting_documentation_item_data.to_dict()
                supporting_documentation.append(supporting_documentation_item)

        state: Union[Unset, str] = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        approved_by: Union[None, Unset, str]
        if isinstance(self.approved_by, Unset):
            approved_by = UNSET
        else:
            approved_by = self.approved_by

        created_by: Union[None, Unset, str]
        if isinstance(self.created_by, Unset):
            created_by = UNSET
        else:
            created_by = self.created_by

        created_by_name = self.created_by_name

        created_by_uuid: Union[Unset, str] = UNSET
        if not isinstance(self.created_by_uuid, Unset):
            created_by_uuid = str(self.created_by_uuid)

        applicant_username = self.applicant_username

        applicant_full_name = self.applicant_full_name

        applicant_first_name = self.applicant_first_name

        applicant_last_name = self.applicant_last_name

        applicant_email = self.applicant_email

        applicant_registration_method = self.applicant_registration_method

        applicant_phone_number = self.applicant_phone_number

        applicant_organization = self.applicant_organization

        applicant_organization_country = self.applicant_organization_country

        applicant_organization_type = self.applicant_organization_type

        applicant_organization_registry_code = self.applicant_organization_registry_code

        applicant_organization_vat_code = self.applicant_organization_vat_code

        applicant_organization_address: Union[None, Unset, str]
        if isinstance(self.applicant_organization_address, Unset):
            applicant_organization_address = UNSET
        else:
            applicant_organization_address = self.applicant_organization_address

        applicant_job_title = self.applicant_job_title

        applicant_affiliations: Union[Unset, list[str]] = UNSET
        if not isinstance(self.applicant_affiliations, Unset):
            applicant_affiliations = self.applicant_affiliations

        applicant_gender: Union[None, Unset, str]
        if isinstance(self.applicant_gender, Unset):
            applicant_gender = UNSET
        elif isinstance(self.applicant_gender, GenderEnum):
            applicant_gender = self.applicant_gender.value
        elif isinstance(self.applicant_gender, BlankEnum):
            applicant_gender = self.applicant_gender.value
        else:
            applicant_gender = self.applicant_gender

        applicant_personal_title = self.applicant_personal_title

        applicant_place_of_birth = self.applicant_place_of_birth

        applicant_address = self.applicant_address

        applicant_country_of_residence = self.applicant_country_of_residence

        applicant_nationality = self.applicant_nationality

        applicant_nationalities: Union[Unset, list[str]] = UNSET
        if not isinstance(self.applicant_nationalities, Unset):
            applicant_nationalities = self.applicant_nationalities

        applicant_eduperson_assurance: Union[Unset, list[str]] = UNSET
        if not isinstance(self.applicant_eduperson_assurance, Unset):
            applicant_eduperson_assurance = self.applicant_eduperson_assurance

        applicant_identity_source = self.applicant_identity_source

        applicant_civil_number: Union[None, Unset, str]
        if isinstance(self.applicant_civil_number, Unset):
            applicant_civil_number = UNSET
        else:
            applicant_civil_number = self.applicant_civil_number

        applicant_birth_date: Union[None, Unset, str]
        if isinstance(self.applicant_birth_date, Unset):
            applicant_birth_date = UNSET
        elif isinstance(self.applicant_birth_date, datetime.date):
            applicant_birth_date = self.applicant_birth_date.isoformat()
        else:
            applicant_birth_date = self.applicant_birth_date

        applicant_active_isds: Union[Unset, list[str]] = UNSET
        if not isinstance(self.applicant_active_isds, Unset):
            applicant_active_isds = self.applicant_active_isds

        project: Union[None, Unset, str]
        if isinstance(self.project, Unset):
            project = UNSET
        else:
            project = self.project

        round_: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.round_, Unset):
            round_ = self.round_.to_dict()

        call_uuid: Union[Unset, str] = UNSET
        if not isinstance(self.call_uuid, Unset):
            call_uuid = str(self.call_uuid)

        call_name = self.call_name

        call_state: Union[Unset, str] = UNSET
        if not isinstance(self.call_state, Unset):
            call_state = self.call_state.value

        call_managing_organisation_uuid: Union[Unset, str] = UNSET
        if not isinstance(self.call_managing_organisation_uuid, Unset):
            call_managing_organisation_uuid = str(self.call_managing_organisation_uuid)

        call_adoption_required = self.call_adoption_required

        call_single_proposal_manager = self.call_single_proposal_manager

        oecd_fos_2007_code: Union[None, Unset, str]
        if isinstance(self.oecd_fos_2007_code, Unset):
            oecd_fos_2007_code = UNSET
        elif isinstance(self.oecd_fos_2007_code, OecdFos2007CodeEnum):
            oecd_fos_2007_code = self.oecd_fos_2007_code.value
        elif isinstance(self.oecd_fos_2007_code, BlankEnum):
            oecd_fos_2007_code = self.oecd_fos_2007_code.value
        else:
            oecd_fos_2007_code = self.oecd_fos_2007_code

        oecd_fos_2007_label = self.oecd_fos_2007_label

        science_fields: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.science_fields, Unset):
            science_fields = []
            for science_fields_item_data in self.science_fields:
                science_fields_item = science_fields_item_data.to_dict()
                science_fields.append(science_fields_item)

        panel_uuid: Union[None, Unset, str]
        if isinstance(self.panel_uuid, Unset):
            panel_uuid = UNSET
        elif isinstance(self.panel_uuid, UUID):
            panel_uuid = str(self.panel_uuid)
        else:
            panel_uuid = self.panel_uuid

        panel_name: Union[None, Unset, str]
        if isinstance(self.panel_name, Unset):
            panel_name = UNSET
        else:
            panel_name = self.panel_name

        evaluation_track: Union[None, Unset, str]
        if isinstance(self.evaluation_track, Unset):
            evaluation_track = UNSET
        else:
            evaluation_track = self.evaluation_track

        evaluation_track_name: Union[None, Unset, str]
        if isinstance(self.evaluation_track_name, Unset):
            evaluation_track_name = UNSET
        else:
            evaluation_track_name = self.evaluation_track_name

        resubmission_of: Union[None, Unset, dict[str, Any]]
        if isinstance(self.resubmission_of, Unset):
            resubmission_of = UNSET
        elif isinstance(self.resubmission_of, ResubmittedProposal):
            resubmission_of = self.resubmission_of.to_dict()
        else:
            resubmission_of = self.resubmission_of

        resubmission_confirmed_at: Union[None, Unset, str]
        if isinstance(self.resubmission_confirmed_at, Unset):
            resubmission_confirmed_at = UNSET
        elif isinstance(self.resubmission_confirmed_at, datetime.datetime):
            resubmission_confirmed_at = self.resubmission_confirmed_at.isoformat()
        else:
            resubmission_confirmed_at = self.resubmission_confirmed_at

        resubmission_reviewable = self.resubmission_reviewable

        allocation_comment: Union[None, Unset, str]
        if isinstance(self.allocation_comment, Unset):
            allocation_comment = UNSET
        else:
            allocation_comment = self.allocation_comment

        created: Union[Unset, str] = UNSET
        if not isinstance(self.created, Unset):
            created = self.created.isoformat()

        submitted_at: Union[None, Unset, str]
        if isinstance(self.submitted_at, Unset):
            submitted_at = UNSET
        elif isinstance(self.submitted_at, datetime.datetime):
            submitted_at = self.submitted_at.isoformat()
        else:
            submitted_at = self.submitted_at

        compliance_status: Union[None, Unset, dict[str, Any]]
        if isinstance(self.compliance_status, Unset):
            compliance_status = UNSET
        elif isinstance(self.compliance_status, ProposalComplianceStatus):
            compliance_status = self.compliance_status.to_dict()
        else:
            compliance_status = self.compliance_status

        can_submit: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.can_submit, Unset):
            can_submit = self.can_submit.to_dict()

        awaiting_manual_advance = self.awaiting_manual_advance

        decision_held: Union[None, Unset, bool]
        if isinstance(self.decision_held, Unset):
            decision_held = UNSET
        else:
            decision_held = self.decision_held

        open_change_requests: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.open_change_requests, Unset):
            open_change_requests = []
            for open_change_requests_item_data in self.open_change_requests:
                open_change_requests_item = open_change_requests_item_data.to_dict()
                open_change_requests.append(open_change_requests_item)

        reads_own_offerings_only = self.reads_own_offerings_only

        offering_team_providers: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.offering_team_providers, Unset):
            offering_team_providers = []
            for offering_team_providers_item_data in self.offering_team_providers:
                offering_team_providers_item = offering_team_providers_item_data.to_dict()
                offering_team_providers.append(offering_team_providers_item)

        offering_team_views: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.offering_team_views, Unset):
            offering_team_views = []
            for offering_team_views_item_data in self.offering_team_views:
                offering_team_views_item = offering_team_views_item_data.to_dict()
                offering_team_views.append(offering_team_views_item)

        workflow_step: Union[None, Unset, str]
        if isinstance(self.workflow_step, Unset):
            workflow_step = UNSET
        else:
            workflow_step = self.workflow_step

        status_labels: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.status_labels, Unset):
            status_labels = []
            for status_labels_item_data in self.status_labels:
                status_labels_item = status_labels_item_data.to_dict()
                status_labels.append(status_labels_item)

        requested_duration_months: Union[None, Unset, int]
        if isinstance(self.requested_duration_months, Unset):
            requested_duration_months = UNSET
        else:
            requested_duration_months = self.requested_duration_months

        awarded_duration_months: Union[None, Unset, int]
        if isinstance(self.awarded_duration_months, Unset):
            awarded_duration_months = UNSET
        else:
            awarded_duration_months = self.awarded_duration_months

        completed_at: Union[None, Unset, str]
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        post_award_status: Union[None, Unset, str]
        if isinstance(self.post_award_status, Unset):
            post_award_status = UNSET
        elif isinstance(self.post_award_status, PostAwardStatusEnum):
            post_award_status = self.post_award_status.value
        else:
            post_award_status = self.post_award_status

        open_run_uuid: Union[None, Unset, str]
        if isinstance(self.open_run_uuid, Unset):
            open_run_uuid = UNSET
        elif isinstance(self.open_run_uuid, UUID):
            open_run_uuid = str(self.open_run_uuid)
        else:
            open_run_uuid = self.open_run_uuid

        open_run_phase: Union[None, Unset, str]
        if isinstance(self.open_run_phase, Unset):
            open_run_phase = UNSET
        elif isinstance(self.open_run_phase, WorkflowPhaseEnum):
            open_run_phase = self.open_run_phase.value
        else:
            open_run_phase = self.open_run_phase

        extension_requestable_until: Union[None, Unset, str]
        if isinstance(self.extension_requestable_until, Unset):
            extension_requestable_until = UNSET
        elif isinstance(self.extension_requestable_until, datetime.date):
            extension_requestable_until = self.extension_requestable_until.isoformat()
        else:
            extension_requestable_until = self.extension_requestable_until

        final_report_openable = self.final_report_openable

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if url is not UNSET:
            field_dict["url"] = url
        if slug is not UNSET:
            field_dict["slug"] = slug
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if project_name is not UNSET:
            field_dict["project_name"] = project_name
        if project_summary is not UNSET:
            field_dict["project_summary"] = project_summary
        if contact_emails is not UNSET:
            field_dict["contact_emails"] = contact_emails
        if supporting_documentation is not UNSET:
            field_dict["supporting_documentation"] = supporting_documentation
        if state is not UNSET:
            field_dict["state"] = state
        if approved_by is not UNSET:
            field_dict["approved_by"] = approved_by
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if created_by_name is not UNSET:
            field_dict["created_by_name"] = created_by_name
        if created_by_uuid is not UNSET:
            field_dict["created_by_uuid"] = created_by_uuid
        if applicant_username is not UNSET:
            field_dict["applicant_username"] = applicant_username
        if applicant_full_name is not UNSET:
            field_dict["applicant_full_name"] = applicant_full_name
        if applicant_first_name is not UNSET:
            field_dict["applicant_first_name"] = applicant_first_name
        if applicant_last_name is not UNSET:
            field_dict["applicant_last_name"] = applicant_last_name
        if applicant_email is not UNSET:
            field_dict["applicant_email"] = applicant_email
        if applicant_registration_method is not UNSET:
            field_dict["applicant_registration_method"] = applicant_registration_method
        if applicant_phone_number is not UNSET:
            field_dict["applicant_phone_number"] = applicant_phone_number
        if applicant_organization is not UNSET:
            field_dict["applicant_organization"] = applicant_organization
        if applicant_organization_country is not UNSET:
            field_dict["applicant_organization_country"] = applicant_organization_country
        if applicant_organization_type is not UNSET:
            field_dict["applicant_organization_type"] = applicant_organization_type
        if applicant_organization_registry_code is not UNSET:
            field_dict["applicant_organization_registry_code"] = applicant_organization_registry_code
        if applicant_organization_vat_code is not UNSET:
            field_dict["applicant_organization_vat_code"] = applicant_organization_vat_code
        if applicant_organization_address is not UNSET:
            field_dict["applicant_organization_address"] = applicant_organization_address
        if applicant_job_title is not UNSET:
            field_dict["applicant_job_title"] = applicant_job_title
        if applicant_affiliations is not UNSET:
            field_dict["applicant_affiliations"] = applicant_affiliations
        if applicant_gender is not UNSET:
            field_dict["applicant_gender"] = applicant_gender
        if applicant_personal_title is not UNSET:
            field_dict["applicant_personal_title"] = applicant_personal_title
        if applicant_place_of_birth is not UNSET:
            field_dict["applicant_place_of_birth"] = applicant_place_of_birth
        if applicant_address is not UNSET:
            field_dict["applicant_address"] = applicant_address
        if applicant_country_of_residence is not UNSET:
            field_dict["applicant_country_of_residence"] = applicant_country_of_residence
        if applicant_nationality is not UNSET:
            field_dict["applicant_nationality"] = applicant_nationality
        if applicant_nationalities is not UNSET:
            field_dict["applicant_nationalities"] = applicant_nationalities
        if applicant_eduperson_assurance is not UNSET:
            field_dict["applicant_eduperson_assurance"] = applicant_eduperson_assurance
        if applicant_identity_source is not UNSET:
            field_dict["applicant_identity_source"] = applicant_identity_source
        if applicant_civil_number is not UNSET:
            field_dict["applicant_civil_number"] = applicant_civil_number
        if applicant_birth_date is not UNSET:
            field_dict["applicant_birth_date"] = applicant_birth_date
        if applicant_active_isds is not UNSET:
            field_dict["applicant_active_isds"] = applicant_active_isds
        if project is not UNSET:
            field_dict["project"] = project
        if round_ is not UNSET:
            field_dict["round"] = round_
        if call_uuid is not UNSET:
            field_dict["call_uuid"] = call_uuid
        if call_name is not UNSET:
            field_dict["call_name"] = call_name
        if call_state is not UNSET:
            field_dict["call_state"] = call_state
        if call_managing_organisation_uuid is not UNSET:
            field_dict["call_managing_organisation_uuid"] = call_managing_organisation_uuid
        if call_adoption_required is not UNSET:
            field_dict["call_adoption_required"] = call_adoption_required
        if call_single_proposal_manager is not UNSET:
            field_dict["call_single_proposal_manager"] = call_single_proposal_manager
        if oecd_fos_2007_code is not UNSET:
            field_dict["oecd_fos_2007_code"] = oecd_fos_2007_code
        if oecd_fos_2007_label is not UNSET:
            field_dict["oecd_fos_2007_label"] = oecd_fos_2007_label
        if science_fields is not UNSET:
            field_dict["science_fields"] = science_fields
        if panel_uuid is not UNSET:
            field_dict["panel_uuid"] = panel_uuid
        if panel_name is not UNSET:
            field_dict["panel_name"] = panel_name
        if evaluation_track is not UNSET:
            field_dict["evaluation_track"] = evaluation_track
        if evaluation_track_name is not UNSET:
            field_dict["evaluation_track_name"] = evaluation_track_name
        if resubmission_of is not UNSET:
            field_dict["resubmission_of"] = resubmission_of
        if resubmission_confirmed_at is not UNSET:
            field_dict["resubmission_confirmed_at"] = resubmission_confirmed_at
        if resubmission_reviewable is not UNSET:
            field_dict["resubmission_reviewable"] = resubmission_reviewable
        if allocation_comment is not UNSET:
            field_dict["allocation_comment"] = allocation_comment
        if created is not UNSET:
            field_dict["created"] = created
        if submitted_at is not UNSET:
            field_dict["submitted_at"] = submitted_at
        if compliance_status is not UNSET:
            field_dict["compliance_status"] = compliance_status
        if can_submit is not UNSET:
            field_dict["can_submit"] = can_submit
        if awaiting_manual_advance is not UNSET:
            field_dict["awaiting_manual_advance"] = awaiting_manual_advance
        if decision_held is not UNSET:
            field_dict["decision_held"] = decision_held
        if open_change_requests is not UNSET:
            field_dict["open_change_requests"] = open_change_requests
        if reads_own_offerings_only is not UNSET:
            field_dict["reads_own_offerings_only"] = reads_own_offerings_only
        if offering_team_providers is not UNSET:
            field_dict["offering_team_providers"] = offering_team_providers
        if offering_team_views is not UNSET:
            field_dict["offering_team_views"] = offering_team_views
        if workflow_step is not UNSET:
            field_dict["workflow_step"] = workflow_step
        if status_labels is not UNSET:
            field_dict["status_labels"] = status_labels
        if requested_duration_months is not UNSET:
            field_dict["requested_duration_months"] = requested_duration_months
        if awarded_duration_months is not UNSET:
            field_dict["awarded_duration_months"] = awarded_duration_months
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at
        if post_award_status is not UNSET:
            field_dict["post_award_status"] = post_award_status
        if open_run_uuid is not UNSET:
            field_dict["open_run_uuid"] = open_run_uuid
        if open_run_phase is not UNSET:
            field_dict["open_run_phase"] = open_run_phase
        if extension_requestable_until is not UNSET:
            field_dict["extension_requestable_until"] = extension_requestable_until
        if final_report_openable is not UNSET:
            field_dict["final_report_openable"] = final_report_openable

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.nested_round import NestedRound
        from ..models.offering_team_provider import OfferingTeamProvider
        from ..models.proposal_can_submit_response import ProposalCanSubmitResponse
        from ..models.proposal_change_request import ProposalChangeRequest
        from ..models.proposal_compliance_status import ProposalComplianceStatus
        from ..models.proposal_documentation import ProposalDocumentation
        from ..models.proposal_science_field import ProposalScienceField
        from ..models.proposal_status_label import ProposalStatusLabel
        from ..models.resubmitted_proposal import ResubmittedProposal

        d = dict(src_dict)
        _uuid = d.pop("uuid", UNSET)
        uuid: Union[Unset, UUID]
        if isinstance(_uuid, Unset):
            uuid = UNSET
        else:
            uuid = UUID(_uuid)

        url = d.pop("url", UNSET)

        slug = d.pop("slug", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        project_name = d.pop("project_name", UNSET)

        project_summary = d.pop("project_summary", UNSET)

        contact_emails = d.pop("contact_emails", UNSET)

        supporting_documentation = []
        _supporting_documentation = d.pop("supporting_documentation", UNSET)
        for supporting_documentation_item_data in _supporting_documentation or []:
            supporting_documentation_item = ProposalDocumentation.from_dict(supporting_documentation_item_data)

            supporting_documentation.append(supporting_documentation_item)

        _state = d.pop("state", UNSET)
        state: Union[Unset, ProposalStates]
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = ProposalStates(_state)

        def _parse_approved_by(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        approved_by = _parse_approved_by(d.pop("approved_by", UNSET))

        def _parse_created_by(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        created_by = _parse_created_by(d.pop("created_by", UNSET))

        created_by_name = d.pop("created_by_name", UNSET)

        _created_by_uuid = d.pop("created_by_uuid", UNSET)
        created_by_uuid: Union[Unset, UUID]
        if isinstance(_created_by_uuid, Unset):
            created_by_uuid = UNSET
        else:
            created_by_uuid = UUID(_created_by_uuid)

        applicant_username = d.pop("applicant_username", UNSET)

        applicant_full_name = d.pop("applicant_full_name", UNSET)

        applicant_first_name = d.pop("applicant_first_name", UNSET)

        applicant_last_name = d.pop("applicant_last_name", UNSET)

        applicant_email = d.pop("applicant_email", UNSET)

        applicant_registration_method = d.pop("applicant_registration_method", UNSET)

        applicant_phone_number = d.pop("applicant_phone_number", UNSET)

        applicant_organization = d.pop("applicant_organization", UNSET)

        applicant_organization_country = d.pop("applicant_organization_country", UNSET)

        applicant_organization_type = d.pop("applicant_organization_type", UNSET)

        applicant_organization_registry_code = d.pop("applicant_organization_registry_code", UNSET)

        applicant_organization_vat_code = d.pop("applicant_organization_vat_code", UNSET)

        def _parse_applicant_organization_address(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        applicant_organization_address = _parse_applicant_organization_address(
            d.pop("applicant_organization_address", UNSET)
        )

        applicant_job_title = d.pop("applicant_job_title", UNSET)

        applicant_affiliations = cast(list[str], d.pop("applicant_affiliations", UNSET))

        def _parse_applicant_gender(data: object) -> Union[BlankEnum, GenderEnum, None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                applicant_gender_type_0 = GenderEnum(data)

                return applicant_gender_type_0
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                applicant_gender_type_1 = BlankEnum(data)

                return applicant_gender_type_1
            except:  # noqa: E722
                pass
            return cast(Union[BlankEnum, GenderEnum, None, Unset], data)

        applicant_gender = _parse_applicant_gender(d.pop("applicant_gender", UNSET))

        applicant_personal_title = d.pop("applicant_personal_title", UNSET)

        applicant_place_of_birth = d.pop("applicant_place_of_birth", UNSET)

        applicant_address = d.pop("applicant_address", UNSET)

        applicant_country_of_residence = d.pop("applicant_country_of_residence", UNSET)

        applicant_nationality = d.pop("applicant_nationality", UNSET)

        applicant_nationalities = cast(list[str], d.pop("applicant_nationalities", UNSET))

        applicant_eduperson_assurance = cast(list[str], d.pop("applicant_eduperson_assurance", UNSET))

        applicant_identity_source = d.pop("applicant_identity_source", UNSET)

        def _parse_applicant_civil_number(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        applicant_civil_number = _parse_applicant_civil_number(d.pop("applicant_civil_number", UNSET))

        def _parse_applicant_birth_date(data: object) -> Union[None, Unset, datetime.date]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                applicant_birth_date_type_0 = isoparse(data).date()

                return applicant_birth_date_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.date], data)

        applicant_birth_date = _parse_applicant_birth_date(d.pop("applicant_birth_date", UNSET))

        applicant_active_isds = cast(list[str], d.pop("applicant_active_isds", UNSET))

        def _parse_project(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        project = _parse_project(d.pop("project", UNSET))

        _round_ = d.pop("round", UNSET)
        round_: Union[Unset, NestedRound]
        if isinstance(_round_, Unset):
            round_ = UNSET
        else:
            round_ = NestedRound.from_dict(_round_)

        _call_uuid = d.pop("call_uuid", UNSET)
        call_uuid: Union[Unset, UUID]
        if isinstance(_call_uuid, Unset):
            call_uuid = UNSET
        else:
            call_uuid = UUID(_call_uuid)

        call_name = d.pop("call_name", UNSET)

        _call_state = d.pop("call_state", UNSET)
        call_state: Union[Unset, CallStates]
        if isinstance(_call_state, Unset):
            call_state = UNSET
        else:
            call_state = CallStates(_call_state)

        _call_managing_organisation_uuid = d.pop("call_managing_organisation_uuid", UNSET)
        call_managing_organisation_uuid: Union[Unset, UUID]
        if isinstance(_call_managing_organisation_uuid, Unset):
            call_managing_organisation_uuid = UNSET
        else:
            call_managing_organisation_uuid = UUID(_call_managing_organisation_uuid)

        call_adoption_required = d.pop("call_adoption_required", UNSET)

        call_single_proposal_manager = d.pop("call_single_proposal_manager", UNSET)

        def _parse_oecd_fos_2007_code(data: object) -> Union[BlankEnum, None, OecdFos2007CodeEnum, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                oecd_fos_2007_code_type_0 = OecdFos2007CodeEnum(data)

                return oecd_fos_2007_code_type_0
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                oecd_fos_2007_code_type_1 = BlankEnum(data)

                return oecd_fos_2007_code_type_1
            except:  # noqa: E722
                pass
            return cast(Union[BlankEnum, None, OecdFos2007CodeEnum, Unset], data)

        oecd_fos_2007_code = _parse_oecd_fos_2007_code(d.pop("oecd_fos_2007_code", UNSET))

        oecd_fos_2007_label = d.pop("oecd_fos_2007_label", UNSET)

        science_fields = []
        _science_fields = d.pop("science_fields", UNSET)
        for science_fields_item_data in _science_fields or []:
            science_fields_item = ProposalScienceField.from_dict(science_fields_item_data)

            science_fields.append(science_fields_item)

        def _parse_panel_uuid(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                panel_uuid_type_0 = UUID(data)

                return panel_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        panel_uuid = _parse_panel_uuid(d.pop("panel_uuid", UNSET))

        def _parse_panel_name(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        panel_name = _parse_panel_name(d.pop("panel_name", UNSET))

        def _parse_evaluation_track(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        evaluation_track = _parse_evaluation_track(d.pop("evaluation_track", UNSET))

        def _parse_evaluation_track_name(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        evaluation_track_name = _parse_evaluation_track_name(d.pop("evaluation_track_name", UNSET))

        def _parse_resubmission_of(data: object) -> Union["ResubmittedProposal", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                resubmission_of_type_1 = ResubmittedProposal.from_dict(data)

                return resubmission_of_type_1
            except:  # noqa: E722
                pass
            return cast(Union["ResubmittedProposal", None, Unset], data)

        resubmission_of = _parse_resubmission_of(d.pop("resubmission_of", UNSET))

        def _parse_resubmission_confirmed_at(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resubmission_confirmed_at_type_0 = isoparse(data)

                return resubmission_confirmed_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        resubmission_confirmed_at = _parse_resubmission_confirmed_at(d.pop("resubmission_confirmed_at", UNSET))

        resubmission_reviewable = d.pop("resubmission_reviewable", UNSET)

        def _parse_allocation_comment(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        allocation_comment = _parse_allocation_comment(d.pop("allocation_comment", UNSET))

        _created = d.pop("created", UNSET)
        created: Union[Unset, datetime.datetime]
        if isinstance(_created, Unset):
            created = UNSET
        else:
            created = isoparse(_created)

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

        def _parse_compliance_status(data: object) -> Union["ProposalComplianceStatus", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                compliance_status_type_1 = ProposalComplianceStatus.from_dict(data)

                return compliance_status_type_1
            except:  # noqa: E722
                pass
            return cast(Union["ProposalComplianceStatus", None, Unset], data)

        compliance_status = _parse_compliance_status(d.pop("compliance_status", UNSET))

        _can_submit = d.pop("can_submit", UNSET)
        can_submit: Union[Unset, ProposalCanSubmitResponse]
        if isinstance(_can_submit, Unset):
            can_submit = UNSET
        else:
            can_submit = ProposalCanSubmitResponse.from_dict(_can_submit)

        awaiting_manual_advance = d.pop("awaiting_manual_advance", UNSET)

        def _parse_decision_held(data: object) -> Union[None, Unset, bool]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, bool], data)

        decision_held = _parse_decision_held(d.pop("decision_held", UNSET))

        open_change_requests = []
        _open_change_requests = d.pop("open_change_requests", UNSET)
        for open_change_requests_item_data in _open_change_requests or []:
            open_change_requests_item = ProposalChangeRequest.from_dict(open_change_requests_item_data)

            open_change_requests.append(open_change_requests_item)

        reads_own_offerings_only = d.pop("reads_own_offerings_only", UNSET)

        offering_team_providers = []
        _offering_team_providers = d.pop("offering_team_providers", UNSET)
        for offering_team_providers_item_data in _offering_team_providers or []:
            offering_team_providers_item = OfferingTeamProvider.from_dict(offering_team_providers_item_data)

            offering_team_providers.append(offering_team_providers_item)

        offering_team_views = []
        _offering_team_views = d.pop("offering_team_views", UNSET)
        for offering_team_views_item_data in _offering_team_views or []:
            offering_team_views_item = OfferingTeamProvider.from_dict(offering_team_views_item_data)

            offering_team_views.append(offering_team_views_item)

        def _parse_workflow_step(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        workflow_step = _parse_workflow_step(d.pop("workflow_step", UNSET))

        status_labels = []
        _status_labels = d.pop("status_labels", UNSET)
        for status_labels_item_data in _status_labels or []:
            status_labels_item = ProposalStatusLabel.from_dict(status_labels_item_data)

            status_labels.append(status_labels_item)

        def _parse_requested_duration_months(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        requested_duration_months = _parse_requested_duration_months(d.pop("requested_duration_months", UNSET))

        def _parse_awarded_duration_months(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        awarded_duration_months = _parse_awarded_duration_months(d.pop("awarded_duration_months", UNSET))

        def _parse_completed_at(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = isoparse(data)

                return completed_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        completed_at = _parse_completed_at(d.pop("completed_at", UNSET))

        def _parse_post_award_status(data: object) -> Union[None, PostAwardStatusEnum, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                post_award_status_type_0 = PostAwardStatusEnum(data)

                return post_award_status_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, PostAwardStatusEnum, Unset], data)

        post_award_status = _parse_post_award_status(d.pop("post_award_status", UNSET))

        def _parse_open_run_uuid(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                open_run_uuid_type_0 = UUID(data)

                return open_run_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        open_run_uuid = _parse_open_run_uuid(d.pop("open_run_uuid", UNSET))

        def _parse_open_run_phase(data: object) -> Union[None, Unset, WorkflowPhaseEnum]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                open_run_phase_type_0 = WorkflowPhaseEnum(data)

                return open_run_phase_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, WorkflowPhaseEnum], data)

        open_run_phase = _parse_open_run_phase(d.pop("open_run_phase", UNSET))

        def _parse_extension_requestable_until(data: object) -> Union[None, Unset, datetime.date]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                extension_requestable_until_type_0 = isoparse(data).date()

                return extension_requestable_until_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.date], data)

        extension_requestable_until = _parse_extension_requestable_until(d.pop("extension_requestable_until", UNSET))

        final_report_openable = d.pop("final_report_openable", UNSET)

        proposal = cls(
            uuid=uuid,
            url=url,
            slug=slug,
            name=name,
            description=description,
            project_name=project_name,
            project_summary=project_summary,
            contact_emails=contact_emails,
            supporting_documentation=supporting_documentation,
            state=state,
            approved_by=approved_by,
            created_by=created_by,
            created_by_name=created_by_name,
            created_by_uuid=created_by_uuid,
            applicant_username=applicant_username,
            applicant_full_name=applicant_full_name,
            applicant_first_name=applicant_first_name,
            applicant_last_name=applicant_last_name,
            applicant_email=applicant_email,
            applicant_registration_method=applicant_registration_method,
            applicant_phone_number=applicant_phone_number,
            applicant_organization=applicant_organization,
            applicant_organization_country=applicant_organization_country,
            applicant_organization_type=applicant_organization_type,
            applicant_organization_registry_code=applicant_organization_registry_code,
            applicant_organization_vat_code=applicant_organization_vat_code,
            applicant_organization_address=applicant_organization_address,
            applicant_job_title=applicant_job_title,
            applicant_affiliations=applicant_affiliations,
            applicant_gender=applicant_gender,
            applicant_personal_title=applicant_personal_title,
            applicant_place_of_birth=applicant_place_of_birth,
            applicant_address=applicant_address,
            applicant_country_of_residence=applicant_country_of_residence,
            applicant_nationality=applicant_nationality,
            applicant_nationalities=applicant_nationalities,
            applicant_eduperson_assurance=applicant_eduperson_assurance,
            applicant_identity_source=applicant_identity_source,
            applicant_civil_number=applicant_civil_number,
            applicant_birth_date=applicant_birth_date,
            applicant_active_isds=applicant_active_isds,
            project=project,
            round_=round_,
            call_uuid=call_uuid,
            call_name=call_name,
            call_state=call_state,
            call_managing_organisation_uuid=call_managing_organisation_uuid,
            call_adoption_required=call_adoption_required,
            call_single_proposal_manager=call_single_proposal_manager,
            oecd_fos_2007_code=oecd_fos_2007_code,
            oecd_fos_2007_label=oecd_fos_2007_label,
            science_fields=science_fields,
            panel_uuid=panel_uuid,
            panel_name=panel_name,
            evaluation_track=evaluation_track,
            evaluation_track_name=evaluation_track_name,
            resubmission_of=resubmission_of,
            resubmission_confirmed_at=resubmission_confirmed_at,
            resubmission_reviewable=resubmission_reviewable,
            allocation_comment=allocation_comment,
            created=created,
            submitted_at=submitted_at,
            compliance_status=compliance_status,
            can_submit=can_submit,
            awaiting_manual_advance=awaiting_manual_advance,
            decision_held=decision_held,
            open_change_requests=open_change_requests,
            reads_own_offerings_only=reads_own_offerings_only,
            offering_team_providers=offering_team_providers,
            offering_team_views=offering_team_views,
            workflow_step=workflow_step,
            status_labels=status_labels,
            requested_duration_months=requested_duration_months,
            awarded_duration_months=awarded_duration_months,
            completed_at=completed_at,
            post_award_status=post_award_status,
            open_run_uuid=open_run_uuid,
            open_run_phase=open_run_phase,
            extension_requestable_until=extension_requestable_until,
            final_report_openable=final_report_openable,
        )

        proposal.additional_properties = d
        return proposal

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
