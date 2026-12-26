import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.call_states import CallStates
from ..models.evaluation_start_enum import EvaluationStartEnum
from ..models.publish_results_enum import PublishResultsEnum
from ..models.resource_template_selection_mode_enum import ResourceTemplateSelectionModeEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.call_document import CallDocument
    from ..models.call_offering_component_bounds import CallOfferingComponentBounds
    from ..models.call_proposal_field_config import CallProposalFieldConfig
    from ..models.call_resource_template import CallResourceTemplate
    from ..models.nested_requested_offering import NestedRequestedOffering
    from ..models.nested_round import NestedRound


T = TypeVar("T", bound="PublicCall")


@_attrs_define
class PublicCall:
    """
    Attributes:
        url (Union[Unset, str]):
        uuid (Union[Unset, UUID]):
        created (Union[Unset, datetime.datetime]):
        start_date (Union[Unset, datetime.datetime]):
        end_date (Union[None, Unset, datetime.datetime]):
        slug (Union[Unset, str]): URL-friendly identifier. Only editable by staff users.
        name (Union[Unset, str]):
        description (Union[Unset, str]):
        image (Union[None, Unset, str]):
        state (Union[Unset, CallStates]):
        manager (Union[Unset, str]):
        manager_uuid (Union[Unset, UUID]):
        customer_name (Union[Unset, str]):
        customer_uuid (Union[Unset, UUID]):
        offerings (Union[Unset, list['NestedRequestedOffering']]):
        rounds (Union[Unset, list['NestedRound']]):
        documents (Union[Unset, list['CallDocument']]):
        resource_templates (Union[Unset, list['CallResourceTemplate']]):
        fixed_duration_in_days (Union[None, Unset, int]): Fixed duration in days that applies to all proposals in this
            call
        allowed_duration_months (Union[Unset, list[int]]): Durations, in months, the applicant chooses the project's
            length from; empty when the call offers no choice.
        max_prepaid_duration_months (Union[None, Unset, int]): The longest prepaid subscription, in whole months, that
            fits inside fixed_duration_in_days measured from today; null when the call fixes no duration.
        backend_id (Union[Unset, str]):
        external_url (Union[None, Unset, str]):
        reviewer_identity_visible_to_submitters (Union[Unset, bool]): Whether proposal applicants can see reviewer
            identities. If False, reviewers appear as 'Reviewer 1', 'Reviewer 2', etc.
        reviews_visible_to_submitters (Union[Unset, bool]): Whether proposal applicants can see review comments and
            scores. Applicants still see what an applicant step lists as its input steps, such as the reviews they respond
            to.
        has_eligibility_restrictions (Union[Unset, bool]): Check if call has any eligibility restrictions configured.
        proposal_field_config (Union[Unset, CallProposalFieldConfig]):
        evaluation_start (Union[Unset, EvaluationStartEnum]):
        publish_results (Union[Unset, PublishResultsEnum]):
        resource_template_selection_mode (Union[Unset, ResourceTemplateSelectionModeEnum]):
        single_proposal_manager (Union[Unset, bool]): Whether a proposal has one proposal manager at a time. Giving
            someone else the role then hands the proposal over: they become its applicant, and the previous manager stays on
            the team as a proposal administrator. Cannot be switched on while an undecided proposal has several managers.
        project_name_template (Union[None, Unset, str]): Name given to the project an accepted proposal creates.
            Placeholders: {proposal_name}, {proposal_slug}, {call_prefix}, {call_slug}, {call_name}, {round_start},
            {round_slug}, {org_slug}, {year}. Empty means {call_prefix} - {round_start} - {proposal_name}.
        component_rules (Union[Unset, list['CallOfferingComponentBounds']]): What a proposal may request of each
            component of the call's accepted offerings, in the component's unit and per its limit period.
    """

    url: Union[Unset, str] = UNSET
    uuid: Union[Unset, UUID] = UNSET
    created: Union[Unset, datetime.datetime] = UNSET
    start_date: Union[Unset, datetime.datetime] = UNSET
    end_date: Union[None, Unset, datetime.datetime] = UNSET
    slug: Union[Unset, str] = UNSET
    name: Union[Unset, str] = UNSET
    description: Union[Unset, str] = UNSET
    image: Union[None, Unset, str] = UNSET
    state: Union[Unset, CallStates] = UNSET
    manager: Union[Unset, str] = UNSET
    manager_uuid: Union[Unset, UUID] = UNSET
    customer_name: Union[Unset, str] = UNSET
    customer_uuid: Union[Unset, UUID] = UNSET
    offerings: Union[Unset, list["NestedRequestedOffering"]] = UNSET
    rounds: Union[Unset, list["NestedRound"]] = UNSET
    documents: Union[Unset, list["CallDocument"]] = UNSET
    resource_templates: Union[Unset, list["CallResourceTemplate"]] = UNSET
    fixed_duration_in_days: Union[None, Unset, int] = UNSET
    allowed_duration_months: Union[Unset, list[int]] = UNSET
    max_prepaid_duration_months: Union[None, Unset, int] = UNSET
    backend_id: Union[Unset, str] = UNSET
    external_url: Union[None, Unset, str] = UNSET
    reviewer_identity_visible_to_submitters: Union[Unset, bool] = UNSET
    reviews_visible_to_submitters: Union[Unset, bool] = UNSET
    has_eligibility_restrictions: Union[Unset, bool] = UNSET
    proposal_field_config: Union[Unset, "CallProposalFieldConfig"] = UNSET
    evaluation_start: Union[Unset, EvaluationStartEnum] = UNSET
    publish_results: Union[Unset, PublishResultsEnum] = UNSET
    resource_template_selection_mode: Union[Unset, ResourceTemplateSelectionModeEnum] = UNSET
    single_proposal_manager: Union[Unset, bool] = UNSET
    project_name_template: Union[None, Unset, str] = UNSET
    component_rules: Union[Unset, list["CallOfferingComponentBounds"]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        uuid: Union[Unset, str] = UNSET
        if not isinstance(self.uuid, Unset):
            uuid = str(self.uuid)

        created: Union[Unset, str] = UNSET
        if not isinstance(self.created, Unset):
            created = self.created.isoformat()

        start_date: Union[Unset, str] = UNSET
        if not isinstance(self.start_date, Unset):
            start_date = self.start_date.isoformat()

        end_date: Union[None, Unset, str]
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.datetime):
            end_date = self.end_date.isoformat()
        else:
            end_date = self.end_date

        slug = self.slug

        name = self.name

        description = self.description

        image: Union[None, Unset, str]
        if isinstance(self.image, Unset):
            image = UNSET
        else:
            image = self.image

        state: Union[Unset, str] = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        manager = self.manager

        manager_uuid: Union[Unset, str] = UNSET
        if not isinstance(self.manager_uuid, Unset):
            manager_uuid = str(self.manager_uuid)

        customer_name = self.customer_name

        customer_uuid: Union[Unset, str] = UNSET
        if not isinstance(self.customer_uuid, Unset):
            customer_uuid = str(self.customer_uuid)

        offerings: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.offerings, Unset):
            offerings = []
            for offerings_item_data in self.offerings:
                offerings_item = offerings_item_data.to_dict()
                offerings.append(offerings_item)

        rounds: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.rounds, Unset):
            rounds = []
            for rounds_item_data in self.rounds:
                rounds_item = rounds_item_data.to_dict()
                rounds.append(rounds_item)

        documents: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.documents, Unset):
            documents = []
            for documents_item_data in self.documents:
                documents_item = documents_item_data.to_dict()
                documents.append(documents_item)

        resource_templates: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.resource_templates, Unset):
            resource_templates = []
            for resource_templates_item_data in self.resource_templates:
                resource_templates_item = resource_templates_item_data.to_dict()
                resource_templates.append(resource_templates_item)

        fixed_duration_in_days: Union[None, Unset, int]
        if isinstance(self.fixed_duration_in_days, Unset):
            fixed_duration_in_days = UNSET
        else:
            fixed_duration_in_days = self.fixed_duration_in_days

        allowed_duration_months: Union[Unset, list[int]] = UNSET
        if not isinstance(self.allowed_duration_months, Unset):
            allowed_duration_months = self.allowed_duration_months

        max_prepaid_duration_months: Union[None, Unset, int]
        if isinstance(self.max_prepaid_duration_months, Unset):
            max_prepaid_duration_months = UNSET
        else:
            max_prepaid_duration_months = self.max_prepaid_duration_months

        backend_id = self.backend_id

        external_url: Union[None, Unset, str]
        if isinstance(self.external_url, Unset):
            external_url = UNSET
        else:
            external_url = self.external_url

        reviewer_identity_visible_to_submitters = self.reviewer_identity_visible_to_submitters

        reviews_visible_to_submitters = self.reviews_visible_to_submitters

        has_eligibility_restrictions = self.has_eligibility_restrictions

        proposal_field_config: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.proposal_field_config, Unset):
            proposal_field_config = self.proposal_field_config.to_dict()

        evaluation_start: Union[Unset, str] = UNSET
        if not isinstance(self.evaluation_start, Unset):
            evaluation_start = self.evaluation_start.value

        publish_results: Union[Unset, str] = UNSET
        if not isinstance(self.publish_results, Unset):
            publish_results = self.publish_results.value

        resource_template_selection_mode: Union[Unset, str] = UNSET
        if not isinstance(self.resource_template_selection_mode, Unset):
            resource_template_selection_mode = self.resource_template_selection_mode.value

        single_proposal_manager = self.single_proposal_manager

        project_name_template: Union[None, Unset, str]
        if isinstance(self.project_name_template, Unset):
            project_name_template = UNSET
        else:
            project_name_template = self.project_name_template

        component_rules: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.component_rules, Unset):
            component_rules = []
            for component_rules_item_data in self.component_rules:
                component_rules_item = component_rules_item_data.to_dict()
                component_rules.append(component_rules_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if url is not UNSET:
            field_dict["url"] = url
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if created is not UNSET:
            field_dict["created"] = created
        if start_date is not UNSET:
            field_dict["start_date"] = start_date
        if end_date is not UNSET:
            field_dict["end_date"] = end_date
        if slug is not UNSET:
            field_dict["slug"] = slug
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if image is not UNSET:
            field_dict["image"] = image
        if state is not UNSET:
            field_dict["state"] = state
        if manager is not UNSET:
            field_dict["manager"] = manager
        if manager_uuid is not UNSET:
            field_dict["manager_uuid"] = manager_uuid
        if customer_name is not UNSET:
            field_dict["customer_name"] = customer_name
        if customer_uuid is not UNSET:
            field_dict["customer_uuid"] = customer_uuid
        if offerings is not UNSET:
            field_dict["offerings"] = offerings
        if rounds is not UNSET:
            field_dict["rounds"] = rounds
        if documents is not UNSET:
            field_dict["documents"] = documents
        if resource_templates is not UNSET:
            field_dict["resource_templates"] = resource_templates
        if fixed_duration_in_days is not UNSET:
            field_dict["fixed_duration_in_days"] = fixed_duration_in_days
        if allowed_duration_months is not UNSET:
            field_dict["allowed_duration_months"] = allowed_duration_months
        if max_prepaid_duration_months is not UNSET:
            field_dict["max_prepaid_duration_months"] = max_prepaid_duration_months
        if backend_id is not UNSET:
            field_dict["backend_id"] = backend_id
        if external_url is not UNSET:
            field_dict["external_url"] = external_url
        if reviewer_identity_visible_to_submitters is not UNSET:
            field_dict["reviewer_identity_visible_to_submitters"] = reviewer_identity_visible_to_submitters
        if reviews_visible_to_submitters is not UNSET:
            field_dict["reviews_visible_to_submitters"] = reviews_visible_to_submitters
        if has_eligibility_restrictions is not UNSET:
            field_dict["has_eligibility_restrictions"] = has_eligibility_restrictions
        if proposal_field_config is not UNSET:
            field_dict["proposal_field_config"] = proposal_field_config
        if evaluation_start is not UNSET:
            field_dict["evaluation_start"] = evaluation_start
        if publish_results is not UNSET:
            field_dict["publish_results"] = publish_results
        if resource_template_selection_mode is not UNSET:
            field_dict["resource_template_selection_mode"] = resource_template_selection_mode
        if single_proposal_manager is not UNSET:
            field_dict["single_proposal_manager"] = single_proposal_manager
        if project_name_template is not UNSET:
            field_dict["project_name_template"] = project_name_template
        if component_rules is not UNSET:
            field_dict["component_rules"] = component_rules

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.call_document import CallDocument
        from ..models.call_offering_component_bounds import CallOfferingComponentBounds
        from ..models.call_proposal_field_config import CallProposalFieldConfig
        from ..models.call_resource_template import CallResourceTemplate
        from ..models.nested_requested_offering import NestedRequestedOffering
        from ..models.nested_round import NestedRound

        d = dict(src_dict)
        url = d.pop("url", UNSET)

        _uuid = d.pop("uuid", UNSET)
        uuid: Union[Unset, UUID]
        if isinstance(_uuid, Unset):
            uuid = UNSET
        else:
            uuid = UUID(_uuid)

        _created = d.pop("created", UNSET)
        created: Union[Unset, datetime.datetime]
        if isinstance(_created, Unset):
            created = UNSET
        else:
            created = isoparse(_created)

        _start_date = d.pop("start_date", UNSET)
        start_date: Union[Unset, datetime.datetime]
        if isinstance(_start_date, Unset):
            start_date = UNSET
        else:
            start_date = isoparse(_start_date)

        def _parse_end_date(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = isoparse(data)

                return end_date_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        end_date = _parse_end_date(d.pop("end_date", UNSET))

        slug = d.pop("slug", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        def _parse_image(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        image = _parse_image(d.pop("image", UNSET))

        _state = d.pop("state", UNSET)
        state: Union[Unset, CallStates]
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = CallStates(_state)

        manager = d.pop("manager", UNSET)

        _manager_uuid = d.pop("manager_uuid", UNSET)
        manager_uuid: Union[Unset, UUID]
        if isinstance(_manager_uuid, Unset):
            manager_uuid = UNSET
        else:
            manager_uuid = UUID(_manager_uuid)

        customer_name = d.pop("customer_name", UNSET)

        _customer_uuid = d.pop("customer_uuid", UNSET)
        customer_uuid: Union[Unset, UUID]
        if isinstance(_customer_uuid, Unset):
            customer_uuid = UNSET
        else:
            customer_uuid = UUID(_customer_uuid)

        offerings = []
        _offerings = d.pop("offerings", UNSET)
        for offerings_item_data in _offerings or []:
            offerings_item = NestedRequestedOffering.from_dict(offerings_item_data)

            offerings.append(offerings_item)

        rounds = []
        _rounds = d.pop("rounds", UNSET)
        for rounds_item_data in _rounds or []:
            rounds_item = NestedRound.from_dict(rounds_item_data)

            rounds.append(rounds_item)

        documents = []
        _documents = d.pop("documents", UNSET)
        for documents_item_data in _documents or []:
            documents_item = CallDocument.from_dict(documents_item_data)

            documents.append(documents_item)

        resource_templates = []
        _resource_templates = d.pop("resource_templates", UNSET)
        for resource_templates_item_data in _resource_templates or []:
            resource_templates_item = CallResourceTemplate.from_dict(resource_templates_item_data)

            resource_templates.append(resource_templates_item)

        def _parse_fixed_duration_in_days(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        fixed_duration_in_days = _parse_fixed_duration_in_days(d.pop("fixed_duration_in_days", UNSET))

        allowed_duration_months = cast(list[int], d.pop("allowed_duration_months", UNSET))

        def _parse_max_prepaid_duration_months(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        max_prepaid_duration_months = _parse_max_prepaid_duration_months(d.pop("max_prepaid_duration_months", UNSET))

        backend_id = d.pop("backend_id", UNSET)

        def _parse_external_url(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        external_url = _parse_external_url(d.pop("external_url", UNSET))

        reviewer_identity_visible_to_submitters = d.pop("reviewer_identity_visible_to_submitters", UNSET)

        reviews_visible_to_submitters = d.pop("reviews_visible_to_submitters", UNSET)

        has_eligibility_restrictions = d.pop("has_eligibility_restrictions", UNSET)

        _proposal_field_config = d.pop("proposal_field_config", UNSET)
        proposal_field_config: Union[Unset, CallProposalFieldConfig]
        if isinstance(_proposal_field_config, Unset):
            proposal_field_config = UNSET
        else:
            proposal_field_config = CallProposalFieldConfig.from_dict(_proposal_field_config)

        _evaluation_start = d.pop("evaluation_start", UNSET)
        evaluation_start: Union[Unset, EvaluationStartEnum]
        if isinstance(_evaluation_start, Unset):
            evaluation_start = UNSET
        else:
            evaluation_start = EvaluationStartEnum(_evaluation_start)

        _publish_results = d.pop("publish_results", UNSET)
        publish_results: Union[Unset, PublishResultsEnum]
        if isinstance(_publish_results, Unset):
            publish_results = UNSET
        else:
            publish_results = PublishResultsEnum(_publish_results)

        _resource_template_selection_mode = d.pop("resource_template_selection_mode", UNSET)
        resource_template_selection_mode: Union[Unset, ResourceTemplateSelectionModeEnum]
        if isinstance(_resource_template_selection_mode, Unset):
            resource_template_selection_mode = UNSET
        else:
            resource_template_selection_mode = ResourceTemplateSelectionModeEnum(_resource_template_selection_mode)

        single_proposal_manager = d.pop("single_proposal_manager", UNSET)

        def _parse_project_name_template(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        project_name_template = _parse_project_name_template(d.pop("project_name_template", UNSET))

        component_rules = []
        _component_rules = d.pop("component_rules", UNSET)
        for component_rules_item_data in _component_rules or []:
            component_rules_item = CallOfferingComponentBounds.from_dict(component_rules_item_data)

            component_rules.append(component_rules_item)

        public_call = cls(
            url=url,
            uuid=uuid,
            created=created,
            start_date=start_date,
            end_date=end_date,
            slug=slug,
            name=name,
            description=description,
            image=image,
            state=state,
            manager=manager,
            manager_uuid=manager_uuid,
            customer_name=customer_name,
            customer_uuid=customer_uuid,
            offerings=offerings,
            rounds=rounds,
            documents=documents,
            resource_templates=resource_templates,
            fixed_duration_in_days=fixed_duration_in_days,
            allowed_duration_months=allowed_duration_months,
            max_prepaid_duration_months=max_prepaid_duration_months,
            backend_id=backend_id,
            external_url=external_url,
            reviewer_identity_visible_to_submitters=reviewer_identity_visible_to_submitters,
            reviews_visible_to_submitters=reviews_visible_to_submitters,
            has_eligibility_restrictions=has_eligibility_restrictions,
            proposal_field_config=proposal_field_config,
            evaluation_start=evaluation_start,
            publish_results=publish_results,
            resource_template_selection_mode=resource_template_selection_mode,
            single_proposal_manager=single_proposal_manager,
            project_name_template=project_name_template,
            component_rules=component_rules,
        )

        public_call.additional_properties = d
        return public_call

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
