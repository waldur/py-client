from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.coi_type_enum import CoiTypeEnum
from ..models.expert_availability_enum import ExpertAvailabilityEnum

T = TypeVar("T", bound="ProposalRoleCandidate")


@_attrs_define
class ProposalRoleCandidate:
    """
    Attributes:
        uuid (UUID):
        full_name (str):
        email (Union[None, str]): Shown to staff and those overseeing the call only.
        username (str):
        holds_role (bool): Whether the user already holds the role on the proposal.
        holds_other_role (bool): The user holds another evaluator role on the proposal; one person holds one, so they
            cannot be assigned.
        held_role_name (Union[None, str]): The evaluator role the user holds on the proposal, if any.
        has_recorded_conflict (Union[None, bool]): A conflict of interest is recorded for the user and the proposal, not
            dismissed or waived; they cannot be assigned. Shown to whoever may assign the role -- a panel's chair included,
            without the conflict's type or evidence. For a role any user may hold, null for anyone but staff and those
            overseeing the call. Recorded conflicts only: detection runs again when the user is assigned.
        conflict_type (Union[CoiTypeEnum, None]): The type of the conflict of interest recorded for the user and the
            proposal, the latest when several stand. Null without one, and for anyone but staff and those overseeing the
            call.
        conflict_reason (Union[None, str]): The recorded conflict's evidence, as the call's conflict-of-interest list
            shows it (evidence_description): why the user cannot be assigned. Null as conflict_type is.
        has_reviewer_profile (bool): Without a reviewer profile no conflict can be on record: the user is checked by
            their own declaration only.
        expertise_match (Union[None, float]): How well the user's reviewer profile (expertise keywords, recent
            publications, biography) matches the proposal, from 0 to 1, by the call's matching configuration. Comparable
            between the candidates of one list only. Null without a reviewer profile, for a profile out of good standing,
            while reviewer profiles are turned off, and for a role any user may hold.
        awaits_expert_contract (Union[None, bool]): The call requires a signed expert contract and none of the user's
            covers the proposal's round: assigned, the role waits for it and gives no access until it is signed. Null for a
            role anyone may hold, to those who do not oversee the call's evaluators.
        availability (Union[ExpertAvailabilityEnum, None]): Whether the expert is available for the proposal's round: as
            the call's managers decided it, else as the expert answered it. Null without either.
        availability_set_by_office (bool): The call's managers decided the availability, not the expert.
        round_count (int): How many proposals of the round the expert holds the role on, picks waiting for approval
            included.
        round_lead_count (int): Of those, how many as the role's lead.
        round_second_count (int): Of those, how many not as the lead.
        workload_limit (Union[None, int]): The call's workload limit per round; null for none.
        workload_warning (bool): The expert already holds the role on as many proposals of the round as the call's
            workload limit: another pick takes them above it. Nothing is refused.
    """

    uuid: UUID
    full_name: str
    email: Union[None, str]
    username: str
    holds_role: bool
    holds_other_role: bool
    held_role_name: Union[None, str]
    has_recorded_conflict: Union[None, bool]
    conflict_type: Union[CoiTypeEnum, None]
    conflict_reason: Union[None, str]
    has_reviewer_profile: bool
    expertise_match: Union[None, float]
    awaits_expert_contract: Union[None, bool]
    availability: Union[ExpertAvailabilityEnum, None]
    availability_set_by_office: bool
    round_count: int
    round_lead_count: int
    round_second_count: int
    workload_limit: Union[None, int]
    workload_warning: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = str(self.uuid)

        full_name = self.full_name

        email: Union[None, str]
        email = self.email

        username = self.username

        holds_role = self.holds_role

        holds_other_role = self.holds_other_role

        held_role_name: Union[None, str]
        held_role_name = self.held_role_name

        has_recorded_conflict: Union[None, bool]
        has_recorded_conflict = self.has_recorded_conflict

        conflict_type: Union[None, str]
        if isinstance(self.conflict_type, CoiTypeEnum):
            conflict_type = self.conflict_type.value
        else:
            conflict_type = self.conflict_type

        conflict_reason: Union[None, str]
        conflict_reason = self.conflict_reason

        has_reviewer_profile = self.has_reviewer_profile

        expertise_match: Union[None, float]
        expertise_match = self.expertise_match

        awaits_expert_contract: Union[None, bool]
        awaits_expert_contract = self.awaits_expert_contract

        availability: Union[None, str]
        if isinstance(self.availability, ExpertAvailabilityEnum):
            availability = self.availability.value
        else:
            availability = self.availability

        availability_set_by_office = self.availability_set_by_office

        round_count = self.round_count

        round_lead_count = self.round_lead_count

        round_second_count = self.round_second_count

        workload_limit: Union[None, int]
        workload_limit = self.workload_limit

        workload_warning = self.workload_warning

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "full_name": full_name,
                "email": email,
                "username": username,
                "holds_role": holds_role,
                "holds_other_role": holds_other_role,
                "held_role_name": held_role_name,
                "has_recorded_conflict": has_recorded_conflict,
                "conflict_type": conflict_type,
                "conflict_reason": conflict_reason,
                "has_reviewer_profile": has_reviewer_profile,
                "expertise_match": expertise_match,
                "awaits_expert_contract": awaits_expert_contract,
                "availability": availability,
                "availability_set_by_office": availability_set_by_office,
                "round_count": round_count,
                "round_lead_count": round_lead_count,
                "round_second_count": round_second_count,
                "workload_limit": workload_limit,
                "workload_warning": workload_warning,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        full_name = d.pop("full_name")

        def _parse_email(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        email = _parse_email(d.pop("email"))

        username = d.pop("username")

        holds_role = d.pop("holds_role")

        holds_other_role = d.pop("holds_other_role")

        def _parse_held_role_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        held_role_name = _parse_held_role_name(d.pop("held_role_name"))

        def _parse_has_recorded_conflict(data: object) -> Union[None, bool]:
            if data is None:
                return data
            return cast(Union[None, bool], data)

        has_recorded_conflict = _parse_has_recorded_conflict(d.pop("has_recorded_conflict"))

        def _parse_conflict_type(data: object) -> Union[CoiTypeEnum, None]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                conflict_type_type_0 = CoiTypeEnum(data)

                return conflict_type_type_0
            except:  # noqa: E722
                pass
            return cast(Union[CoiTypeEnum, None], data)

        conflict_type = _parse_conflict_type(d.pop("conflict_type"))

        def _parse_conflict_reason(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        conflict_reason = _parse_conflict_reason(d.pop("conflict_reason"))

        has_reviewer_profile = d.pop("has_reviewer_profile")

        def _parse_expertise_match(data: object) -> Union[None, float]:
            if data is None:
                return data
            return cast(Union[None, float], data)

        expertise_match = _parse_expertise_match(d.pop("expertise_match"))

        def _parse_awaits_expert_contract(data: object) -> Union[None, bool]:
            if data is None:
                return data
            return cast(Union[None, bool], data)

        awaits_expert_contract = _parse_awaits_expert_contract(d.pop("awaits_expert_contract"))

        def _parse_availability(data: object) -> Union[ExpertAvailabilityEnum, None]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                availability_type_0 = ExpertAvailabilityEnum(data)

                return availability_type_0
            except:  # noqa: E722
                pass
            return cast(Union[ExpertAvailabilityEnum, None], data)

        availability = _parse_availability(d.pop("availability"))

        availability_set_by_office = d.pop("availability_set_by_office")

        round_count = d.pop("round_count")

        round_lead_count = d.pop("round_lead_count")

        round_second_count = d.pop("round_second_count")

        def _parse_workload_limit(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        workload_limit = _parse_workload_limit(d.pop("workload_limit"))

        workload_warning = d.pop("workload_warning")

        proposal_role_candidate = cls(
            uuid=uuid,
            full_name=full_name,
            email=email,
            username=username,
            holds_role=holds_role,
            holds_other_role=holds_other_role,
            held_role_name=held_role_name,
            has_recorded_conflict=has_recorded_conflict,
            conflict_type=conflict_type,
            conflict_reason=conflict_reason,
            has_reviewer_profile=has_reviewer_profile,
            expertise_match=expertise_match,
            awaits_expert_contract=awaits_expert_contract,
            availability=availability,
            availability_set_by_office=availability_set_by_office,
            round_count=round_count,
            round_lead_count=round_lead_count,
            round_second_count=round_second_count,
            workload_limit=workload_limit,
            workload_warning=workload_warning,
        )

        proposal_role_candidate.additional_properties = d
        return proposal_role_candidate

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
