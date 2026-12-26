import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.call_states import CallStates
from ..models.requested_offering_states import RequestedOfferingStates
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.base_public_plan import BasePublicPlan
    from ..models.call_offering_component_bounds import CallOfferingComponentBounds
    from ..models.call_pool_summary import CallPoolSummary
    from ..models.nested_round import NestedRound
    from ..models.offering_component import OfferingComponent
    from ..models.offering_options import OfferingOptions
    from ..models.provider_requested_offering_attributes import ProviderRequestedOfferingAttributes


T = TypeVar("T", bound="ProviderRequestedOffering")


@_attrs_define
class ProviderRequestedOffering:
    """
    Attributes:
        uuid (UUID):
        state (RequestedOfferingStates):
        offering (str):
        offering_name (str):
        offering_uuid (UUID):
        offering_type (str):
        provider_name (str):
        category_uuid (UUID):
        category_name (str):
        call_managing_organisation (str):
        plan (Union[None, str]):
        plan_details (BasePublicPlan):
        options (OfferingOptions):
        components (list['OfferingComponent']):
        request_checklist (Union[None, UUID]): The form asked on each resource request for this offering; null when the
            offering asks no questions of a request.
        request_checklist_name (Union[None, str]):
        created (datetime.datetime):
        url (str):
        call_name (str):
        call_uuid (UUID):
        call_state (CallStates):
        call (str):
        current_round (Union['NestedRound', None]): The call's round that matters now: the open one, else the next to
            open, else the one that ended last.
        rounds (list['NestedRound']): The rounds whose proposals may request the offering. Empty: every round of the
            call.
        proposals_count (int): Proposals, past their draft, requesting the offering in this call.
        offering_managers_count (int): People holding the offering manager role on the offering: the team the call's
            offering-team steps hand work to.
        team_steps_count (int): Enabled steps of the call's workflow the offering's team completes or contributes to.
        description (str):
        created_by_name (str):
        created_by_email (str):
        component_rules (list['CallOfferingComponentBounds']): What a proposal may request of each component: what the
            provider commits to by accepting.
        pools (list['CallPoolSummary']): How much of each component the call awards, overall or per round.
        default_delegate_uuid (Union[None, UUID]):
        default_delegate_name (Union[None, str]):
        contact_email (str): Where the provider is reached about awards on this offering, such as the conditions it
            accepted a proposal under. The offering's managers when empty.
        attributes (Union[Unset, ProviderRequestedOfferingAttributes]):
        require_purchase_order (Union[Unset, bool]): Whether a purchase order must accompany a resource request for this
            offering before the proposal can be submitted. Defaults to the offering's require_purchase_order_upload, and
            stays under the call manager's control afterwards.
        optional_to_accept (Union[Unset, bool]): Whether an applicant may decline what is awarded on this offering while
            accepting the rest of the award, in the award response. A declined item is not provisioned.
        single_request_per_proposal (Union[Unset, bool]): Whether a proposal may hold at most one request for this
            offering, and its award at most one item on it. Cannot be switched on while a draft proposal holds several
            requests for the offering.
        rejection_reason (Union[Unset, str]): Why the provider declined to take part in the call.
    """

    uuid: UUID
    state: RequestedOfferingStates
    offering: str
    offering_name: str
    offering_uuid: UUID
    offering_type: str
    provider_name: str
    category_uuid: UUID
    category_name: str
    call_managing_organisation: str
    plan: Union[None, str]
    plan_details: "BasePublicPlan"
    options: "OfferingOptions"
    components: list["OfferingComponent"]
    request_checklist: Union[None, UUID]
    request_checklist_name: Union[None, str]
    created: datetime.datetime
    url: str
    call_name: str
    call_uuid: UUID
    call_state: CallStates
    call: str
    current_round: Union["NestedRound", None]
    rounds: list["NestedRound"]
    proposals_count: int
    offering_managers_count: int
    team_steps_count: int
    description: str
    created_by_name: str
    created_by_email: str
    component_rules: list["CallOfferingComponentBounds"]
    pools: list["CallPoolSummary"]
    default_delegate_uuid: Union[None, UUID]
    default_delegate_name: Union[None, str]
    contact_email: str
    attributes: Union[Unset, "ProviderRequestedOfferingAttributes"] = UNSET
    require_purchase_order: Union[Unset, bool] = UNSET
    optional_to_accept: Union[Unset, bool] = UNSET
    single_request_per_proposal: Union[Unset, bool] = UNSET
    rejection_reason: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.nested_round import NestedRound

        uuid = str(self.uuid)

        state = self.state.value

        offering = self.offering

        offering_name = self.offering_name

        offering_uuid = str(self.offering_uuid)

        offering_type = self.offering_type

        provider_name = self.provider_name

        category_uuid = str(self.category_uuid)

        category_name = self.category_name

        call_managing_organisation = self.call_managing_organisation

        plan: Union[None, str]
        plan = self.plan

        plan_details = self.plan_details.to_dict()

        options = self.options.to_dict()

        components = []
        for components_item_data in self.components:
            components_item = components_item_data.to_dict()
            components.append(components_item)

        request_checklist: Union[None, str]
        if isinstance(self.request_checklist, UUID):
            request_checklist = str(self.request_checklist)
        else:
            request_checklist = self.request_checklist

        request_checklist_name: Union[None, str]
        request_checklist_name = self.request_checklist_name

        created = self.created.isoformat()

        url = self.url

        call_name = self.call_name

        call_uuid = str(self.call_uuid)

        call_state = self.call_state.value

        call = self.call

        current_round: Union[None, dict[str, Any]]
        if isinstance(self.current_round, NestedRound):
            current_round = self.current_round.to_dict()
        else:
            current_round = self.current_round

        rounds = []
        for rounds_item_data in self.rounds:
            rounds_item = rounds_item_data.to_dict()
            rounds.append(rounds_item)

        proposals_count = self.proposals_count

        offering_managers_count = self.offering_managers_count

        team_steps_count = self.team_steps_count

        description = self.description

        created_by_name = self.created_by_name

        created_by_email = self.created_by_email

        component_rules = []
        for component_rules_item_data in self.component_rules:
            component_rules_item = component_rules_item_data.to_dict()
            component_rules.append(component_rules_item)

        pools = []
        for pools_item_data in self.pools:
            pools_item = pools_item_data.to_dict()
            pools.append(pools_item)

        default_delegate_uuid: Union[None, str]
        if isinstance(self.default_delegate_uuid, UUID):
            default_delegate_uuid = str(self.default_delegate_uuid)
        else:
            default_delegate_uuid = self.default_delegate_uuid

        default_delegate_name: Union[None, str]
        default_delegate_name = self.default_delegate_name

        contact_email = self.contact_email

        attributes: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.attributes, Unset):
            attributes = self.attributes.to_dict()

        require_purchase_order = self.require_purchase_order

        optional_to_accept = self.optional_to_accept

        single_request_per_proposal = self.single_request_per_proposal

        rejection_reason = self.rejection_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "state": state,
                "offering": offering,
                "offering_name": offering_name,
                "offering_uuid": offering_uuid,
                "offering_type": offering_type,
                "provider_name": provider_name,
                "category_uuid": category_uuid,
                "category_name": category_name,
                "call_managing_organisation": call_managing_organisation,
                "plan": plan,
                "plan_details": plan_details,
                "options": options,
                "components": components,
                "request_checklist": request_checklist,
                "request_checklist_name": request_checklist_name,
                "created": created,
                "url": url,
                "call_name": call_name,
                "call_uuid": call_uuid,
                "call_state": call_state,
                "call": call,
                "current_round": current_round,
                "rounds": rounds,
                "proposals_count": proposals_count,
                "offering_managers_count": offering_managers_count,
                "team_steps_count": team_steps_count,
                "description": description,
                "created_by_name": created_by_name,
                "created_by_email": created_by_email,
                "component_rules": component_rules,
                "pools": pools,
                "default_delegate_uuid": default_delegate_uuid,
                "default_delegate_name": default_delegate_name,
                "contact_email": contact_email,
            }
        )
        if attributes is not UNSET:
            field_dict["attributes"] = attributes
        if require_purchase_order is not UNSET:
            field_dict["require_purchase_order"] = require_purchase_order
        if optional_to_accept is not UNSET:
            field_dict["optional_to_accept"] = optional_to_accept
        if single_request_per_proposal is not UNSET:
            field_dict["single_request_per_proposal"] = single_request_per_proposal
        if rejection_reason is not UNSET:
            field_dict["rejection_reason"] = rejection_reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.base_public_plan import BasePublicPlan
        from ..models.call_offering_component_bounds import CallOfferingComponentBounds
        from ..models.call_pool_summary import CallPoolSummary
        from ..models.nested_round import NestedRound
        from ..models.offering_component import OfferingComponent
        from ..models.offering_options import OfferingOptions
        from ..models.provider_requested_offering_attributes import ProviderRequestedOfferingAttributes

        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        state = RequestedOfferingStates(d.pop("state"))

        offering = d.pop("offering")

        offering_name = d.pop("offering_name")

        offering_uuid = UUID(d.pop("offering_uuid"))

        offering_type = d.pop("offering_type")

        provider_name = d.pop("provider_name")

        category_uuid = UUID(d.pop("category_uuid"))

        category_name = d.pop("category_name")

        call_managing_organisation = d.pop("call_managing_organisation")

        def _parse_plan(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        plan = _parse_plan(d.pop("plan"))

        plan_details = BasePublicPlan.from_dict(d.pop("plan_details"))

        options = OfferingOptions.from_dict(d.pop("options"))

        components = []
        _components = d.pop("components")
        for components_item_data in _components:
            components_item = OfferingComponent.from_dict(components_item_data)

            components.append(components_item)

        def _parse_request_checklist(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                request_checklist_type_0 = UUID(data)

                return request_checklist_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        request_checklist = _parse_request_checklist(d.pop("request_checklist"))

        def _parse_request_checklist_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        request_checklist_name = _parse_request_checklist_name(d.pop("request_checklist_name"))

        created = isoparse(d.pop("created"))

        url = d.pop("url")

        call_name = d.pop("call_name")

        call_uuid = UUID(d.pop("call_uuid"))

        call_state = CallStates(d.pop("call_state"))

        call = d.pop("call")

        def _parse_current_round(data: object) -> Union["NestedRound", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                current_round_type_1 = NestedRound.from_dict(data)

                return current_round_type_1
            except:  # noqa: E722
                pass
            return cast(Union["NestedRound", None], data)

        current_round = _parse_current_round(d.pop("current_round"))

        rounds = []
        _rounds = d.pop("rounds")
        for rounds_item_data in _rounds:
            rounds_item = NestedRound.from_dict(rounds_item_data)

            rounds.append(rounds_item)

        proposals_count = d.pop("proposals_count")

        offering_managers_count = d.pop("offering_managers_count")

        team_steps_count = d.pop("team_steps_count")

        description = d.pop("description")

        created_by_name = d.pop("created_by_name")

        created_by_email = d.pop("created_by_email")

        component_rules = []
        _component_rules = d.pop("component_rules")
        for component_rules_item_data in _component_rules:
            component_rules_item = CallOfferingComponentBounds.from_dict(component_rules_item_data)

            component_rules.append(component_rules_item)

        pools = []
        _pools = d.pop("pools")
        for pools_item_data in _pools:
            pools_item = CallPoolSummary.from_dict(pools_item_data)

            pools.append(pools_item)

        def _parse_default_delegate_uuid(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                default_delegate_uuid_type_0 = UUID(data)

                return default_delegate_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        default_delegate_uuid = _parse_default_delegate_uuid(d.pop("default_delegate_uuid"))

        def _parse_default_delegate_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        default_delegate_name = _parse_default_delegate_name(d.pop("default_delegate_name"))

        contact_email = d.pop("contact_email")

        _attributes = d.pop("attributes", UNSET)
        attributes: Union[Unset, ProviderRequestedOfferingAttributes]
        if isinstance(_attributes, Unset):
            attributes = UNSET
        else:
            attributes = ProviderRequestedOfferingAttributes.from_dict(_attributes)

        require_purchase_order = d.pop("require_purchase_order", UNSET)

        optional_to_accept = d.pop("optional_to_accept", UNSET)

        single_request_per_proposal = d.pop("single_request_per_proposal", UNSET)

        rejection_reason = d.pop("rejection_reason", UNSET)

        provider_requested_offering = cls(
            uuid=uuid,
            state=state,
            offering=offering,
            offering_name=offering_name,
            offering_uuid=offering_uuid,
            offering_type=offering_type,
            provider_name=provider_name,
            category_uuid=category_uuid,
            category_name=category_name,
            call_managing_organisation=call_managing_organisation,
            plan=plan,
            plan_details=plan_details,
            options=options,
            components=components,
            request_checklist=request_checklist,
            request_checklist_name=request_checklist_name,
            created=created,
            url=url,
            call_name=call_name,
            call_uuid=call_uuid,
            call_state=call_state,
            call=call,
            current_round=current_round,
            rounds=rounds,
            proposals_count=proposals_count,
            offering_managers_count=offering_managers_count,
            team_steps_count=team_steps_count,
            description=description,
            created_by_name=created_by_name,
            created_by_email=created_by_email,
            component_rules=component_rules,
            pools=pools,
            default_delegate_uuid=default_delegate_uuid,
            default_delegate_name=default_delegate_name,
            contact_email=contact_email,
            attributes=attributes,
            require_purchase_order=require_purchase_order,
            optional_to_accept=optional_to_accept,
            single_request_per_proposal=single_request_per_proposal,
            rejection_reason=rejection_reason,
        )

        provider_requested_offering.additional_properties = d
        return provider_requested_offering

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
