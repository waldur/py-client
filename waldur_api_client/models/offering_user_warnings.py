from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.missing_offering_user import MissingOfferingUser
    from ..models.offering_level_warning import OfferingLevelWarning
    from ..models.offering_user_warning_counts import OfferingUserWarningCounts
    from ..models.resource_warning import ResourceWarning_


T = TypeVar("T", bound="OfferingUserWarnings")


@_attrs_define
class OfferingUserWarnings:
    """
    Attributes:
        account_warnings (OfferingUserWarningCounts):
        missing_accounts (list['MissingOfferingUser']):
        hidden_incomplete_profile (int): Accounts hidden from service providers because profile completeness is enforced
            and their user's profile is incomplete.
        offering_warnings (list['OfferingLevelWarning']):
        resources (list['ResourceWarning_']):
    """

    account_warnings: "OfferingUserWarningCounts"
    missing_accounts: list["MissingOfferingUser"]
    hidden_incomplete_profile: int
    offering_warnings: list["OfferingLevelWarning"]
    resources: list["ResourceWarning_"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_warnings = self.account_warnings.to_dict()

        missing_accounts = []
        for missing_accounts_item_data in self.missing_accounts:
            missing_accounts_item = missing_accounts_item_data.to_dict()
            missing_accounts.append(missing_accounts_item)

        hidden_incomplete_profile = self.hidden_incomplete_profile

        offering_warnings = []
        for offering_warnings_item_data in self.offering_warnings:
            offering_warnings_item = offering_warnings_item_data.to_dict()
            offering_warnings.append(offering_warnings_item)

        resources = []
        for resources_item_data in self.resources:
            resources_item = resources_item_data.to_dict()
            resources.append(resources_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_warnings": account_warnings,
                "missing_accounts": missing_accounts,
                "hidden_incomplete_profile": hidden_incomplete_profile,
                "offering_warnings": offering_warnings,
                "resources": resources,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.missing_offering_user import MissingOfferingUser
        from ..models.offering_level_warning import OfferingLevelWarning
        from ..models.offering_user_warning_counts import OfferingUserWarningCounts
        from ..models.resource_warning import ResourceWarning_

        d = dict(src_dict)
        account_warnings = OfferingUserWarningCounts.from_dict(d.pop("account_warnings"))

        missing_accounts = []
        _missing_accounts = d.pop("missing_accounts")
        for missing_accounts_item_data in _missing_accounts:
            missing_accounts_item = MissingOfferingUser.from_dict(missing_accounts_item_data)

            missing_accounts.append(missing_accounts_item)

        hidden_incomplete_profile = d.pop("hidden_incomplete_profile")

        offering_warnings = []
        _offering_warnings = d.pop("offering_warnings")
        for offering_warnings_item_data in _offering_warnings:
            offering_warnings_item = OfferingLevelWarning.from_dict(offering_warnings_item_data)

            offering_warnings.append(offering_warnings_item)

        resources = []
        _resources = d.pop("resources")
        for resources_item_data in _resources:
            resources_item = ResourceWarning_.from_dict(resources_item_data)

            resources.append(resources_item)

        offering_user_warnings = cls(
            account_warnings=account_warnings,
            missing_accounts=missing_accounts,
            hidden_incomplete_profile=hidden_incomplete_profile,
            offering_warnings=offering_warnings,
            resources=resources,
        )

        offering_user_warnings.additional_properties = d
        return offering_user_warnings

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
