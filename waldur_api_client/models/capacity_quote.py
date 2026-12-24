from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.capacity_quote_component import CapacityQuoteComponent
    from ..models.capacity_quote_offering import CapacityQuoteOffering


T = TypeVar("T", bound="CapacityQuote")


@_attrs_define
class CapacityQuote:
    """
    Attributes:
        exact (bool): Whether the prices are the organization's own, simulated, or the plans' estimates before its
            discounts and credit.
        category_uuid (str):
        category_title (str):
        components (list['CapacityQuoteComponent']):
        offerings (list['CapacityQuoteOffering']):
    """

    exact: bool
    category_uuid: str
    category_title: str
    components: list["CapacityQuoteComponent"]
    offerings: list["CapacityQuoteOffering"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        exact = self.exact

        category_uuid = self.category_uuid

        category_title = self.category_title

        components = []
        for components_item_data in self.components:
            components_item = components_item_data.to_dict()
            components.append(components_item)

        offerings = []
        for offerings_item_data in self.offerings:
            offerings_item = offerings_item_data.to_dict()
            offerings.append(offerings_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "exact": exact,
                "category_uuid": category_uuid,
                "category_title": category_title,
                "components": components,
                "offerings": offerings,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.capacity_quote_component import CapacityQuoteComponent
        from ..models.capacity_quote_offering import CapacityQuoteOffering

        d = dict(src_dict)
        exact = d.pop("exact")

        category_uuid = d.pop("category_uuid")

        category_title = d.pop("category_title")

        components = []
        _components = d.pop("components")
        for components_item_data in _components:
            components_item = CapacityQuoteComponent.from_dict(components_item_data)

            components.append(components_item)

        offerings = []
        _offerings = d.pop("offerings")
        for offerings_item_data in _offerings:
            offerings_item = CapacityQuoteOffering.from_dict(offerings_item_data)

            offerings.append(offerings_item)

        capacity_quote = cls(
            exact=exact,
            category_uuid=category_uuid,
            category_title=category_title,
            components=components,
            offerings=offerings,
        )

        capacity_quote.additional_properties = d
        return capacity_quote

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
