from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.service_quote_item import ServiceQuoteItem


T = TypeVar("T", bound="ServiceQuote")


@_attrs_define
class ServiceQuote:
    """
    Attributes:
        services (list['ServiceQuoteItem']):
        monthly (str):
        one_time (str):
    """

    services: list["ServiceQuoteItem"]
    monthly: str
    one_time: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        services = []
        for services_item_data in self.services:
            services_item = services_item_data.to_dict()
            services.append(services_item)

        monthly = self.monthly

        one_time = self.one_time

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "services": services,
                "monthly": monthly,
                "one_time": one_time,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.service_quote_item import ServiceQuoteItem

        d = dict(src_dict)
        services = []
        _services = d.pop("services")
        for services_item_data in _services:
            services_item = ServiceQuoteItem.from_dict(services_item_data)

            services.append(services_item)

        monthly = d.pop("monthly")

        one_time = d.pop("one_time")

        service_quote = cls(
            services=services,
            monthly=monthly,
            one_time=one_time,
        )

        service_quote.additional_properties = d
        return service_quote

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
