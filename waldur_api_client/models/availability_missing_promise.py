from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AvailabilityMissingPromise")


@_attrs_define
class AvailabilityMissingPromise:
    """
    Attributes:
        offering (str):
        offering_uuid (str): The offering, to link to where its provider states a promise.
        customer_uuid (str): The organization that provides the offering.
        components (list[str]):
    """

    offering: str
    offering_uuid: str
    customer_uuid: str
    components: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        offering = self.offering

        offering_uuid = self.offering_uuid

        customer_uuid = self.customer_uuid

        components = self.components

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "offering": offering,
                "offering_uuid": offering_uuid,
                "customer_uuid": customer_uuid,
                "components": components,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        offering = d.pop("offering")

        offering_uuid = d.pop("offering_uuid")

        customer_uuid = d.pop("customer_uuid")

        components = cast(list[str], d.pop("components"))

        availability_missing_promise = cls(
            offering=offering,
            offering_uuid=offering_uuid,
            customer_uuid=customer_uuid,
            components=components,
        )

        availability_missing_promise.additional_properties = d
        return availability_missing_promise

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
