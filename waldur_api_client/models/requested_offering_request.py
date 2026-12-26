from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.requested_offering_request_attributes import RequestedOfferingRequestAttributes


T = TypeVar("T", bound="RequestedOfferingRequest")


@_attrs_define
class RequestedOfferingRequest:
    """
    Attributes:
        offering (str):
        attributes (Union[Unset, RequestedOfferingRequestAttributes]):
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

    offering: str
    attributes: Union[Unset, "RequestedOfferingRequestAttributes"] = UNSET
    plan: Union[None, Unset, str] = UNSET
    optional_to_accept: Union[Unset, bool] = UNSET
    single_request_per_proposal: Union[Unset, bool] = UNSET
    request_checklist: Union[None, UUID, Unset] = UNSET
    contact_email: Union[Unset, str] = UNSET
    rounds: Union[Unset, list[UUID]] = UNSET
    description: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        offering = self.offering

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
                "offering": offering,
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
        from ..models.requested_offering_request_attributes import RequestedOfferingRequestAttributes

        d = dict(src_dict)
        offering = d.pop("offering")

        _attributes = d.pop("attributes", UNSET)
        attributes: Union[Unset, RequestedOfferingRequestAttributes]
        if isinstance(_attributes, Unset):
            attributes = UNSET
        else:
            attributes = RequestedOfferingRequestAttributes.from_dict(_attributes)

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

        requested_offering_request = cls(
            offering=offering,
            attributes=attributes,
            plan=plan,
            optional_to_accept=optional_to_accept,
            single_request_per_proposal=single_request_per_proposal,
            request_checklist=request_checklist,
            contact_email=contact_email,
            rounds=rounds,
            description=description,
        )

        requested_offering_request.additional_properties = d
        return requested_offering_request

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
