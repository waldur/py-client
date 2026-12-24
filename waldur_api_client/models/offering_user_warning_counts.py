from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="OfferingUserWarningCounts")


@_attrs_define
class OfferingUserWarningCounts:
    """
    Attributes:
        no_username (int):
        stuck_creating (int):
        stuck_validation (int):
        stuck_deleting (int):
        error (int):
        error_without_reason (int):
        without_access (int):
        restricted (int):
        username_conflict (int):
        not_provider_backed (int):
        missing_posix_ids (int):
    """

    no_username: int
    stuck_creating: int
    stuck_validation: int
    stuck_deleting: int
    error: int
    error_without_reason: int
    without_access: int
    restricted: int
    username_conflict: int
    not_provider_backed: int
    missing_posix_ids: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        no_username = self.no_username

        stuck_creating = self.stuck_creating

        stuck_validation = self.stuck_validation

        stuck_deleting = self.stuck_deleting

        error = self.error

        error_without_reason = self.error_without_reason

        without_access = self.without_access

        restricted = self.restricted

        username_conflict = self.username_conflict

        not_provider_backed = self.not_provider_backed

        missing_posix_ids = self.missing_posix_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "no_username": no_username,
                "stuck_creating": stuck_creating,
                "stuck_validation": stuck_validation,
                "stuck_deleting": stuck_deleting,
                "error": error,
                "error_without_reason": error_without_reason,
                "without_access": without_access,
                "restricted": restricted,
                "username_conflict": username_conflict,
                "not_provider_backed": not_provider_backed,
                "missing_posix_ids": missing_posix_ids,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        no_username = d.pop("no_username")

        stuck_creating = d.pop("stuck_creating")

        stuck_validation = d.pop("stuck_validation")

        stuck_deleting = d.pop("stuck_deleting")

        error = d.pop("error")

        error_without_reason = d.pop("error_without_reason")

        without_access = d.pop("without_access")

        restricted = d.pop("restricted")

        username_conflict = d.pop("username_conflict")

        not_provider_backed = d.pop("not_provider_backed")

        missing_posix_ids = d.pop("missing_posix_ids")

        offering_user_warning_counts = cls(
            no_username=no_username,
            stuck_creating=stuck_creating,
            stuck_validation=stuck_validation,
            stuck_deleting=stuck_deleting,
            error=error,
            error_without_reason=error_without_reason,
            without_access=without_access,
            restricted=restricted,
            username_conflict=username_conflict,
            not_provider_backed=not_provider_backed,
            missing_posix_ids=missing_posix_ids,
        )

        offering_user_warning_counts.additional_properties = d
        return offering_user_warning_counts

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
