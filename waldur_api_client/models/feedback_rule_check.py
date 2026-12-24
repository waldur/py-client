from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.feedback_condition_check import FeedbackConditionCheck


T = TypeVar("T", bound="FeedbackRuleCheck")


@_attrs_define
class FeedbackRuleCheck:
    """
    Attributes:
        rule_uuid (str):
        matched (bool):
        conditions (list['FeedbackConditionCheck']):
    """

    rule_uuid: str
    matched: bool
    conditions: list["FeedbackConditionCheck"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rule_uuid = self.rule_uuid

        matched = self.matched

        conditions = []
        for conditions_item_data in self.conditions:
            conditions_item = conditions_item_data.to_dict()
            conditions.append(conditions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rule_uuid": rule_uuid,
                "matched": matched,
                "conditions": conditions,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.feedback_condition_check import FeedbackConditionCheck

        d = dict(src_dict)
        rule_uuid = d.pop("rule_uuid")

        matched = d.pop("matched")

        conditions = []
        _conditions = d.pop("conditions")
        for conditions_item_data in _conditions:
            conditions_item = FeedbackConditionCheck.from_dict(conditions_item_data)

            conditions.append(conditions_item)

        feedback_rule_check = cls(
            rule_uuid=rule_uuid,
            matched=matched,
            conditions=conditions,
        )

        feedback_rule_check.additional_properties = d
        return feedback_rule_check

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
