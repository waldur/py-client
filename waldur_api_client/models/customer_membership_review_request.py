from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CustomerMembershipReviewRequest")


@_attrs_define
class CustomerMembershipReviewRequest:
    """
    Attributes:
        membership_review_enabled (Union[Unset, bool]): Every quarter, the people who may remove members of a project
            confirm who still belongs to it. A project's own setting wins.
        membership_review_popup (Union[Unset, bool]): Show a due membership review as a pop-up when a reviewer opens the
            project, once per session.
        membership_review_emails (Union[Unset, bool]): Email reviewers when a membership review is due and when it is
            overdue.
    """

    membership_review_enabled: Union[Unset, bool] = UNSET
    membership_review_popup: Union[Unset, bool] = UNSET
    membership_review_emails: Union[Unset, bool] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        membership_review_enabled = self.membership_review_enabled

        membership_review_popup = self.membership_review_popup

        membership_review_emails = self.membership_review_emails

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if membership_review_enabled is not UNSET:
            field_dict["membership_review_enabled"] = membership_review_enabled
        if membership_review_popup is not UNSET:
            field_dict["membership_review_popup"] = membership_review_popup
        if membership_review_emails is not UNSET:
            field_dict["membership_review_emails"] = membership_review_emails

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        membership_review_enabled = d.pop("membership_review_enabled", UNSET)

        membership_review_popup = d.pop("membership_review_popup", UNSET)

        membership_review_emails = d.pop("membership_review_emails", UNSET)

        customer_membership_review_request = cls(
            membership_review_enabled=membership_review_enabled,
            membership_review_popup=membership_review_popup,
            membership_review_emails=membership_review_emails,
        )

        customer_membership_review_request.additional_properties = d
        return customer_membership_review_request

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
