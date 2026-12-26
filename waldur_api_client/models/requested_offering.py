import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.requested_offering_states import RequestedOfferingStates
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.base_public_plan import BasePublicPlan
    from ..models.call_offering_component import CallOfferingComponent
    from ..models.offering_component import OfferingComponent
    from ..models.offering_options import OfferingOptions
    from ..models.requestable_component import RequestableComponent
    from ..models.requested_offering_attributes import RequestedOfferingAttributes


T = TypeVar("T", bound="RequestedOffering")


@_attrs_define
class RequestedOffering:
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
        plan_details (BasePublicPlan):
        options (OfferingOptions):
        components (list['OfferingComponent']):
        require_purchase_order (bool): Whether a purchase order must accompany a resource request for this offering
            before the proposal can be submitted. Defaults to the offering's require_purchase_order_upload, and stays under
            the call manager's control afterwards.
        request_checklist_name (Union[None, str]):
        created (datetime.datetime):
        url (str):
        approved_by (Union[None, str]):
        created_by (Union[None, str]):
        created_by_name (str):
        approved_by_name (str):
        component_rules (list['CallOfferingComponent']): What a proposal may request of each component of the offering.
        requestable_components (list['RequestableComponent']): The components a rule can be set for: billed by their
            limit and priced by the call's plan.
        rules_locked (bool): Whether a submitted proposal requests the offering: its component rules can no longer
            change.
        attributes (Union[Unset, RequestedOfferingAttributes]):
        plan (Union[None, Unset, str]):
        optional_to_accept (Union[Unset, bool]): Whether an applicant may decline what is awarded on this offering while
            accepting the rest of the award, in the award response. A declined item is not provisioned.
        single_request_per_proposal (Union[Unset, bool]): Whether a proposal may hold at most one request for this
            offering, and its award at most one item on it. Cannot be switched on while a draft proposal holds several
            requests for the offering.
        request_checklist (Union[None, UUID, Unset]): The form asked on each resource request for this offering, a
            resource_request checklist; null asks nothing. Set or changed only while no proposal has a request on the
            offering.
        contact_email (Union[Unset, str]): Where the provider is reached about awards on this offering, such as the
            conditions it accepted a proposal under. The offering's managers when empty.
        rounds (Union[Unset, list[UUID]]): The rounds whose proposals may request the offering, by UUID. Empty: every
            round of the call, as for an offering added before rounds could be chosen.
        description (Union[Unset, str]):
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
    plan_details: "BasePublicPlan"
    options: "OfferingOptions"
    components: list["OfferingComponent"]
    require_purchase_order: bool
    request_checklist_name: Union[None, str]
    created: datetime.datetime
    url: str
    approved_by: Union[None, str]
    created_by: Union[None, str]
    created_by_name: str
    approved_by_name: str
    component_rules: list["CallOfferingComponent"]
    requestable_components: list["RequestableComponent"]
    rules_locked: bool
    attributes: Union[Unset, "RequestedOfferingAttributes"] = UNSET
    plan: Union[None, Unset, str] = UNSET
    optional_to_accept: Union[Unset, bool] = UNSET
    single_request_per_proposal: Union[Unset, bool] = UNSET
    request_checklist: Union[None, UUID, Unset] = UNSET
    contact_email: Union[Unset, str] = UNSET
    rounds: Union[Unset, list[UUID]] = UNSET
    description: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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

        plan_details = self.plan_details.to_dict()

        options = self.options.to_dict()

        components = []
        for components_item_data in self.components:
            components_item = components_item_data.to_dict()
            components.append(components_item)

        require_purchase_order = self.require_purchase_order

        request_checklist_name: Union[None, str]
        request_checklist_name = self.request_checklist_name

        created = self.created.isoformat()

        url = self.url

        approved_by: Union[None, str]
        approved_by = self.approved_by

        created_by: Union[None, str]
        created_by = self.created_by

        created_by_name = self.created_by_name

        approved_by_name = self.approved_by_name

        component_rules = []
        for component_rules_item_data in self.component_rules:
            component_rules_item = component_rules_item_data.to_dict()
            component_rules.append(component_rules_item)

        requestable_components = []
        for requestable_components_item_data in self.requestable_components:
            requestable_components_item = requestable_components_item_data.to_dict()
            requestable_components.append(requestable_components_item)

        rules_locked = self.rules_locked

        attributes: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.attributes, Unset):
            attributes = self.attributes.to_dict()

        plan: Union[None, Unset, str]
        if isinstance(self.plan, Unset):
            plan = UNSET
        else:
            plan = self.plan

        optional_to_accept = self.optional_to_accept

        single_request_per_proposal = self.single_request_per_proposal

        request_checklist: Union[None, Unset, str]
        if isinstance(self.request_checklist, Unset):
            request_checklist = UNSET
        elif isinstance(self.request_checklist, UUID):
            request_checklist = str(self.request_checklist)
        else:
            request_checklist = self.request_checklist

        contact_email = self.contact_email

        rounds: Union[Unset, list[str]] = UNSET
        if not isinstance(self.rounds, Unset):
            rounds = []
            for rounds_item_data in self.rounds:
                rounds_item = str(rounds_item_data)
                rounds.append(rounds_item)

        description = self.description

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
                "plan_details": plan_details,
                "options": options,
                "components": components,
                "require_purchase_order": require_purchase_order,
                "request_checklist_name": request_checklist_name,
                "created": created,
                "url": url,
                "approved_by": approved_by,
                "created_by": created_by,
                "created_by_name": created_by_name,
                "approved_by_name": approved_by_name,
                "component_rules": component_rules,
                "requestable_components": requestable_components,
                "rules_locked": rules_locked,
            }
        )
        if attributes is not UNSET:
            field_dict["attributes"] = attributes
        if plan is not UNSET:
            field_dict["plan"] = plan
        if optional_to_accept is not UNSET:
            field_dict["optional_to_accept"] = optional_to_accept
        if single_request_per_proposal is not UNSET:
            field_dict["single_request_per_proposal"] = single_request_per_proposal
        if request_checklist is not UNSET:
            field_dict["request_checklist"] = request_checklist
        if contact_email is not UNSET:
            field_dict["contact_email"] = contact_email
        if rounds is not UNSET:
            field_dict["rounds"] = rounds
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.base_public_plan import BasePublicPlan
        from ..models.call_offering_component import CallOfferingComponent
        from ..models.offering_component import OfferingComponent
        from ..models.offering_options import OfferingOptions
        from ..models.requestable_component import RequestableComponent
        from ..models.requested_offering_attributes import RequestedOfferingAttributes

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

        plan_details = BasePublicPlan.from_dict(d.pop("plan_details"))

        options = OfferingOptions.from_dict(d.pop("options"))

        components = []
        _components = d.pop("components")
        for components_item_data in _components:
            components_item = OfferingComponent.from_dict(components_item_data)

            components.append(components_item)

        require_purchase_order = d.pop("require_purchase_order")

        def _parse_request_checklist_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        request_checklist_name = _parse_request_checklist_name(d.pop("request_checklist_name"))

        created = isoparse(d.pop("created"))

        url = d.pop("url")

        def _parse_approved_by(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        approved_by = _parse_approved_by(d.pop("approved_by"))

        def _parse_created_by(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        created_by = _parse_created_by(d.pop("created_by"))

        created_by_name = d.pop("created_by_name")

        approved_by_name = d.pop("approved_by_name")

        component_rules = []
        _component_rules = d.pop("component_rules")
        for component_rules_item_data in _component_rules:
            component_rules_item = CallOfferingComponent.from_dict(component_rules_item_data)

            component_rules.append(component_rules_item)

        requestable_components = []
        _requestable_components = d.pop("requestable_components")
        for requestable_components_item_data in _requestable_components:
            requestable_components_item = RequestableComponent.from_dict(requestable_components_item_data)

            requestable_components.append(requestable_components_item)

        rules_locked = d.pop("rules_locked")

        _attributes = d.pop("attributes", UNSET)
        attributes: Union[Unset, RequestedOfferingAttributes]
        if isinstance(_attributes, Unset):
            attributes = UNSET
        else:
            attributes = RequestedOfferingAttributes.from_dict(_attributes)

        def _parse_plan(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        plan = _parse_plan(d.pop("plan", UNSET))

        optional_to_accept = d.pop("optional_to_accept", UNSET)

        single_request_per_proposal = d.pop("single_request_per_proposal", UNSET)

        def _parse_request_checklist(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                request_checklist_type_0 = UUID(data)

                return request_checklist_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        request_checklist = _parse_request_checklist(d.pop("request_checklist", UNSET))

        contact_email = d.pop("contact_email", UNSET)

        rounds = []
        _rounds = d.pop("rounds", UNSET)
        for rounds_item_data in _rounds or []:
            rounds_item = UUID(rounds_item_data)

            rounds.append(rounds_item)

        description = d.pop("description", UNSET)

        requested_offering = cls(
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
            plan_details=plan_details,
            options=options,
            components=components,
            require_purchase_order=require_purchase_order,
            request_checklist_name=request_checklist_name,
            created=created,
            url=url,
            approved_by=approved_by,
            created_by=created_by,
            created_by_name=created_by_name,
            approved_by_name=approved_by_name,
            component_rules=component_rules,
            requestable_components=requestable_components,
            rules_locked=rules_locked,
            attributes=attributes,
            plan=plan,
            optional_to_accept=optional_to_accept,
            single_request_per_proposal=single_request_per_proposal,
            request_checklist=request_checklist,
            contact_email=contact_email,
            rounds=rounds,
            description=description,
        )

        requested_offering.additional_properties = d
        return requested_offering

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
