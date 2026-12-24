from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.capacity_sizing_request_sizing import CapacitySizingRequestSizing


T = TypeVar("T", bound="CapacitySizingRequest")


@_attrs_define
class CapacitySizingRequest:
    """
    Attributes:
        key (str): The caller's name for the sizing: an environment and a year.
        sizing (CapacitySizingRequestSizing): Amounts by category component type, such as vcpu, ram, storage.
    """

    key: str
    sizing: "CapacitySizingRequestSizing"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        sizing = self.sizing.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "sizing": sizing,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.capacity_sizing_request_sizing import CapacitySizingRequestSizing

        d = dict(src_dict)
        key = d.pop("key")

        sizing = CapacitySizingRequestSizing.from_dict(d.pop("sizing"))

        capacity_sizing_request = cls(
            key=key,
            sizing=sizing,
        )

        capacity_sizing_request.additional_properties = d
        return capacity_sizing_request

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
