from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.feedback_rule_check import FeedbackRuleCheck


T = TypeVar("T", bound="FeedbackAudienceCheck")


@_attrs_define
class FeedbackAudienceCheck:
    """
    Attributes:
        matched (bool):
        rules (list['FeedbackRuleCheck']):
    """

    matched: bool
    rules: list["FeedbackRuleCheck"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        matched = self.matched

        rules = []
        for rules_item_data in self.rules:
            rules_item = rules_item_data.to_dict()
            rules.append(rules_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "matched": matched,
                "rules": rules,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.feedback_rule_check import FeedbackRuleCheck

        d = dict(src_dict)
        matched = d.pop("matched")

        rules = []
        _rules = d.pop("rules")
        for rules_item_data in _rules:
            rules_item = FeedbackRuleCheck.from_dict(rules_item_data)

            rules.append(rules_item)

        feedback_audience_check = cls(
            matched=matched,
            rules=rules,
        )

        feedback_audience_check.additional_properties = d
        return feedback_audience_check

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
