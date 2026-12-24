from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.user_kinds_enum import UserKindsEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.feedback_audience_rule_request_user_claims import FeedbackAudienceRuleRequestUserClaims
    from ..models.named_uuid_request import NamedUuidRequest


T = TypeVar("T", bound="FeedbackAudienceRuleRequest")


@_attrs_define
class FeedbackAudienceRuleRequest:
    """
    Attributes:
        roles (Union[Unset, list['NamedUuidRequest']]):
        customers (Union[Unset, list['NamedUuidRequest']]):
        offerings (Union[Unset, list['NamedUuidRequest']]):
        users (Union[Unset, list['NamedUuidRequest']]):
        user_kinds (Union[Unset, list[UserKindsEnum]]):
        user_email_patterns (Union[Unset, list[str]]):
        user_affiliations (Union[Unset, list[str]]):
        user_identity_sources (Union[Unset, list[str]]):
        user_nationalities (Union[Unset, list[str]]):
        user_organization_types (Union[Unset, list[str]]):
        user_assurance_levels (Union[Unset, list[str]]):
        user_claims (Union[Unset, FeedbackAudienceRuleRequestUserClaims]):
    """

    roles: Union[Unset, list["NamedUuidRequest"]] = UNSET
    customers: Union[Unset, list["NamedUuidRequest"]] = UNSET
    offerings: Union[Unset, list["NamedUuidRequest"]] = UNSET
    users: Union[Unset, list["NamedUuidRequest"]] = UNSET
    user_kinds: Union[Unset, list[UserKindsEnum]] = UNSET
    user_email_patterns: Union[Unset, list[str]] = UNSET
    user_affiliations: Union[Unset, list[str]] = UNSET
    user_identity_sources: Union[Unset, list[str]] = UNSET
    user_nationalities: Union[Unset, list[str]] = UNSET
    user_organization_types: Union[Unset, list[str]] = UNSET
    user_assurance_levels: Union[Unset, list[str]] = UNSET
    user_claims: Union[Unset, "FeedbackAudienceRuleRequestUserClaims"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        roles: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.roles, Unset):
            roles = []
            for roles_item_data in self.roles:
                roles_item = roles_item_data.to_dict()
                roles.append(roles_item)

        customers: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.customers, Unset):
            customers = []
            for customers_item_data in self.customers:
                customers_item = customers_item_data.to_dict()
                customers.append(customers_item)

        offerings: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.offerings, Unset):
            offerings = []
            for offerings_item_data in self.offerings:
                offerings_item = offerings_item_data.to_dict()
                offerings.append(offerings_item)

        users: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.users, Unset):
            users = []
            for users_item_data in self.users:
                users_item = users_item_data.to_dict()
                users.append(users_item)

        user_kinds: Union[Unset, list[str]] = UNSET
        if not isinstance(self.user_kinds, Unset):
            user_kinds = []
            for user_kinds_item_data in self.user_kinds:
                user_kinds_item = user_kinds_item_data.value
                user_kinds.append(user_kinds_item)

        user_email_patterns: Union[Unset, list[str]] = UNSET
        if not isinstance(self.user_email_patterns, Unset):
            user_email_patterns = self.user_email_patterns

        user_affiliations: Union[Unset, list[str]] = UNSET
        if not isinstance(self.user_affiliations, Unset):
            user_affiliations = self.user_affiliations

        user_identity_sources: Union[Unset, list[str]] = UNSET
        if not isinstance(self.user_identity_sources, Unset):
            user_identity_sources = self.user_identity_sources

        user_nationalities: Union[Unset, list[str]] = UNSET
        if not isinstance(self.user_nationalities, Unset):
            user_nationalities = self.user_nationalities

        user_organization_types: Union[Unset, list[str]] = UNSET
        if not isinstance(self.user_organization_types, Unset):
            user_organization_types = self.user_organization_types

        user_assurance_levels: Union[Unset, list[str]] = UNSET
        if not isinstance(self.user_assurance_levels, Unset):
            user_assurance_levels = self.user_assurance_levels

        user_claims: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.user_claims, Unset):
            user_claims = self.user_claims.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if roles is not UNSET:
            field_dict["roles"] = roles
        if customers is not UNSET:
            field_dict["customers"] = customers
        if offerings is not UNSET:
            field_dict["offerings"] = offerings
        if users is not UNSET:
            field_dict["users"] = users
        if user_kinds is not UNSET:
            field_dict["user_kinds"] = user_kinds
        if user_email_patterns is not UNSET:
            field_dict["user_email_patterns"] = user_email_patterns
        if user_affiliations is not UNSET:
            field_dict["user_affiliations"] = user_affiliations
        if user_identity_sources is not UNSET:
            field_dict["user_identity_sources"] = user_identity_sources
        if user_nationalities is not UNSET:
            field_dict["user_nationalities"] = user_nationalities
        if user_organization_types is not UNSET:
            field_dict["user_organization_types"] = user_organization_types
        if user_assurance_levels is not UNSET:
            field_dict["user_assurance_levels"] = user_assurance_levels
        if user_claims is not UNSET:
            field_dict["user_claims"] = user_claims

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.feedback_audience_rule_request_user_claims import FeedbackAudienceRuleRequestUserClaims
        from ..models.named_uuid_request import NamedUuidRequest

        d = dict(src_dict)
        roles = []
        _roles = d.pop("roles", UNSET)
        for roles_item_data in _roles or []:
            roles_item = NamedUuidRequest.from_dict(roles_item_data)

            roles.append(roles_item)

        customers = []
        _customers = d.pop("customers", UNSET)
        for customers_item_data in _customers or []:
            customers_item = NamedUuidRequest.from_dict(customers_item_data)

            customers.append(customers_item)

        offerings = []
        _offerings = d.pop("offerings", UNSET)
        for offerings_item_data in _offerings or []:
            offerings_item = NamedUuidRequest.from_dict(offerings_item_data)

            offerings.append(offerings_item)

        users = []
        _users = d.pop("users", UNSET)
        for users_item_data in _users or []:
            users_item = NamedUuidRequest.from_dict(users_item_data)

            users.append(users_item)

        user_kinds = []
        _user_kinds = d.pop("user_kinds", UNSET)
        for user_kinds_item_data in _user_kinds or []:
            user_kinds_item = UserKindsEnum(user_kinds_item_data)

            user_kinds.append(user_kinds_item)

        user_email_patterns = cast(list[str], d.pop("user_email_patterns", UNSET))

        user_affiliations = cast(list[str], d.pop("user_affiliations", UNSET))

        user_identity_sources = cast(list[str], d.pop("user_identity_sources", UNSET))

        user_nationalities = cast(list[str], d.pop("user_nationalities", UNSET))

        user_organization_types = cast(list[str], d.pop("user_organization_types", UNSET))

        user_assurance_levels = cast(list[str], d.pop("user_assurance_levels", UNSET))

        _user_claims = d.pop("user_claims", UNSET)
        user_claims: Union[Unset, FeedbackAudienceRuleRequestUserClaims]
        if isinstance(_user_claims, Unset):
            user_claims = UNSET
        else:
            user_claims = FeedbackAudienceRuleRequestUserClaims.from_dict(_user_claims)

        feedback_audience_rule_request = cls(
            roles=roles,
            customers=customers,
            offerings=offerings,
            users=users,
            user_kinds=user_kinds,
            user_email_patterns=user_email_patterns,
            user_affiliations=user_affiliations,
            user_identity_sources=user_identity_sources,
            user_nationalities=user_nationalities,
            user_organization_types=user_organization_types,
            user_assurance_levels=user_assurance_levels,
            user_claims=user_claims,
        )

        feedback_audience_rule_request.additional_properties = d
        return feedback_audience_rule_request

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
