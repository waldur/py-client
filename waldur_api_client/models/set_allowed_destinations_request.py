from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SetAllowedDestinationsRequest")


@_attrs_define
class SetAllowedDestinationsRequest:
    """
    Attributes:
        allowed_destinations (Union[None, str]): Comma-separated patterns, such as 'brics.aip1.*'. Null or an empty
            string lifts the restriction.
    """

    allowed_destinations: Union[None, str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allowed_destinations: Union[None, str]
        allowed_destinations = self.allowed_destinations

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "allowed_destinations": allowed_destinations,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_allowed_destinations(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        allowed_destinations = _parse_allowed_destinations(d.pop("allowed_destinations"))

        set_allowed_destinations_request = cls(
            allowed_destinations=allowed_destinations,
        )

        set_allowed_destinations_request.additional_properties = d
        return set_allowed_destinations_request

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
