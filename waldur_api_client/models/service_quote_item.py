from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.service_line import ServiceLine


T = TypeVar("T", bound="ServiceQuoteItem")


@_attrs_define
class ServiceQuoteItem:
    """
    Attributes:
        key (str):
        offering_uuid (str):
        offering_name (str):
        category_title (str):
        plan_uuid (str):
        plan_name (str):
        monthly (str):
        one_time (str):
        lines (list['ServiceLine']):
    """

    key: str
    offering_uuid: str
    offering_name: str
    category_title: str
    plan_uuid: str
    plan_name: str
    monthly: str
    one_time: str
    lines: list["ServiceLine"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        offering_uuid = self.offering_uuid

        offering_name = self.offering_name

        category_title = self.category_title

        plan_uuid = self.plan_uuid

        plan_name = self.plan_name

        monthly = self.monthly

        one_time = self.one_time

        lines = []
        for lines_item_data in self.lines:
            lines_item = lines_item_data.to_dict()
            lines.append(lines_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "offering_uuid": offering_uuid,
                "offering_name": offering_name,
                "category_title": category_title,
                "plan_uuid": plan_uuid,
                "plan_name": plan_name,
                "monthly": monthly,
                "one_time": one_time,
                "lines": lines,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.service_line import ServiceLine

        d = dict(src_dict)
        key = d.pop("key")

        offering_uuid = d.pop("offering_uuid")

        offering_name = d.pop("offering_name")

        category_title = d.pop("category_title")

        plan_uuid = d.pop("plan_uuid")

        plan_name = d.pop("plan_name")

        monthly = d.pop("monthly")

        one_time = d.pop("one_time")

        lines = []
        _lines = d.pop("lines")
        for lines_item_data in _lines:
            lines_item = ServiceLine.from_dict(lines_item_data)

            lines.append(lines_item)

        service_quote_item = cls(
            key=key,
            offering_uuid=offering_uuid,
            offering_name=offering_name,
            category_title=category_title,
            plan_uuid=plan_uuid,
            plan_name=plan_name,
            monthly=monthly,
            one_time=one_time,
            lines=lines,
        )

        service_quote_item.additional_properties = d
        return service_quote_item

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
