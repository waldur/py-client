import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

if TYPE_CHECKING:
    from ..models.suggestion_change import SuggestionChange


T = TypeVar("T", bound="Suggestion")


@_attrs_define
class Suggestion:
    """
    Attributes:
        kind (str): redundancy, planned or cheaper_plan, which carry changes; price_change or unpriced, which are
            informational.
        key (str): Identifies the suggestion across requests.
        title (str):
        detail (str): The concrete proposal or finding.
        component_uuid (Union[None, str]):
        resource_uuid (Union[None, str]):
        changes (list['SuggestionChange']): The changes that make the suggestion, as the estimate takes them; empty for
            an informational one.
        monthly_difference (Union[None, str]): How the suggestion moves the infosystem's monthly cost, or null when it
            is not known.
        yearly_difference (Union[None, str]):
        effective_month (Union[None, datetime.date]): For price_change: the first day of the month it applies from.
        plan_description (str): The description of the plan the suggestion moves to, which may promise a different
            service level.
        plus_usage (bool): What the suggestion adds is also billed by usage, which the differences leave out.
    """

    kind: str
    key: str
    title: str
    detail: str
    component_uuid: Union[None, str]
    resource_uuid: Union[None, str]
    changes: list["SuggestionChange"]
    monthly_difference: Union[None, str]
    yearly_difference: Union[None, str]
    effective_month: Union[None, datetime.date]
    plan_description: str
    plus_usage: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        key = self.key

        title = self.title

        detail = self.detail

        component_uuid: Union[None, str]
        component_uuid = self.component_uuid

        resource_uuid: Union[None, str]
        resource_uuid = self.resource_uuid

        changes = []
        for changes_item_data in self.changes:
            changes_item = changes_item_data.to_dict()
            changes.append(changes_item)

        monthly_difference: Union[None, str]
        monthly_difference = self.monthly_difference

        yearly_difference: Union[None, str]
        yearly_difference = self.yearly_difference

        effective_month: Union[None, str]
        if isinstance(self.effective_month, datetime.date):
            effective_month = self.effective_month.isoformat()
        else:
            effective_month = self.effective_month

        plan_description = self.plan_description

        plus_usage = self.plus_usage

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "key": key,
                "title": title,
                "detail": detail,
                "component_uuid": component_uuid,
                "resource_uuid": resource_uuid,
                "changes": changes,
                "monthly_difference": monthly_difference,
                "yearly_difference": yearly_difference,
                "effective_month": effective_month,
                "plan_description": plan_description,
                "plus_usage": plus_usage,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.suggestion_change import SuggestionChange

        d = dict(src_dict)
        kind = d.pop("kind")

        key = d.pop("key")

        title = d.pop("title")

        detail = d.pop("detail")

        def _parse_component_uuid(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        component_uuid = _parse_component_uuid(d.pop("component_uuid"))

        def _parse_resource_uuid(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        resource_uuid = _parse_resource_uuid(d.pop("resource_uuid"))

        changes = []
        _changes = d.pop("changes")
        for changes_item_data in _changes:
            changes_item = SuggestionChange.from_dict(changes_item_data)

            changes.append(changes_item)

        def _parse_monthly_difference(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        monthly_difference = _parse_monthly_difference(d.pop("monthly_difference"))

        def _parse_yearly_difference(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        yearly_difference = _parse_yearly_difference(d.pop("yearly_difference"))

        def _parse_effective_month(data: object) -> Union[None, datetime.date]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                effective_month_type_0 = isoparse(data).date()

                return effective_month_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.date], data)

        effective_month = _parse_effective_month(d.pop("effective_month"))

        plan_description = d.pop("plan_description")

        plus_usage = d.pop("plus_usage")

        suggestion = cls(
            kind=kind,
            key=key,
            title=title,
            detail=detail,
            component_uuid=component_uuid,
            resource_uuid=resource_uuid,
            changes=changes,
            monthly_difference=monthly_difference,
            yearly_difference=yearly_difference,
            effective_month=effective_month,
            plan_description=plan_description,
            plus_usage=plus_usage,
        )

        suggestion.additional_properties = d
        return suggestion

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
