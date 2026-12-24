from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.feedback_audience_rule_request import FeedbackAudienceRuleRequest


T = TypeVar("T", bound="FeedbackAudienceDraftRequest")


@_attrs_define
class FeedbackAudienceDraftRequest:
    """
    Attributes:
        audience_rules (list['FeedbackAudienceRuleRequest']):
        user (Union[None, UUID, Unset]):
    """

    audience_rules: list["FeedbackAudienceRuleRequest"]
    user: Union[None, UUID, Unset] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        audience_rules = []
        for audience_rules_item_data in self.audience_rules:
            audience_rules_item = audience_rules_item_data.to_dict()
            audience_rules.append(audience_rules_item)

        user: Union[None, Unset, str]
        if isinstance(self.user, Unset):
            user = UNSET
        elif isinstance(self.user, UUID):
            user = str(self.user)
        else:
            user = self.user

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "audience_rules": audience_rules,
            }
        )
        if user is not UNSET:
            field_dict["user"] = user

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.feedback_audience_rule_request import FeedbackAudienceRuleRequest

        d = dict(src_dict)
        audience_rules = []
        _audience_rules = d.pop("audience_rules")
        for audience_rules_item_data in _audience_rules:
            audience_rules_item = FeedbackAudienceRuleRequest.from_dict(audience_rules_item_data)

            audience_rules.append(audience_rules_item)

        def _parse_user(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                user_type_0 = UUID(data)

                return user_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        user = _parse_user(d.pop("user", UNSET))

        feedback_audience_draft_request = cls(
            audience_rules=audience_rules,
            user=user,
        )

        feedback_audience_draft_request.additional_properties = d
        return feedback_audience_draft_request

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
