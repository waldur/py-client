from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.quote_component import QuoteComponent


T = TypeVar("T", bound="Quote")


@_attrs_define
class Quote:
    """
    Attributes:
        tier (str):
        kind (str):
        scale (str): The sizing priced as a share of production's.
        one_of_each (bool): Whether one of each function is priced, not production's count.
        components (list['QuoteComponent']):
        monthly (str):
        yearly (str):
        complete (bool): Whether every function has an offering that covers it.
    """

    tier: str
    kind: str
    scale: str
    one_of_each: bool
    components: list["QuoteComponent"]
    monthly: str
    yearly: str
    complete: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tier = self.tier

        kind = self.kind

        scale = self.scale

        one_of_each = self.one_of_each

        components = []
        for components_item_data in self.components:
            components_item = components_item_data.to_dict()
            components.append(components_item)

        monthly = self.monthly

        yearly = self.yearly

        complete = self.complete

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tier": tier,
                "kind": kind,
                "scale": scale,
                "one_of_each": one_of_each,
                "components": components,
                "monthly": monthly,
                "yearly": yearly,
                "complete": complete,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.quote_component import QuoteComponent

        d = dict(src_dict)
        tier = d.pop("tier")

        kind = d.pop("kind")

        scale = d.pop("scale")

        one_of_each = d.pop("one_of_each")

        components = []
        _components = d.pop("components")
        for components_item_data in _components:
            components_item = QuoteComponent.from_dict(components_item_data)

            components.append(components_item)

        monthly = d.pop("monthly")

        yearly = d.pop("yearly")

        complete = d.pop("complete")

        quote = cls(
            tier=tier,
            kind=kind,
            scale=scale,
            one_of_each=one_of_each,
            components=components,
            monthly=monthly,
            yearly=yearly,
            complete=complete,
        )

        quote.additional_properties = d
        return quote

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
