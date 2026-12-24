from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.offering_promise_source_enum import OfferingPromiseSourceEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="OfferingPromiseRequest")


@_attrs_define
class OfferingPromiseRequest:
    """
    Attributes:
        offering (UUID):
        availability (str): The promised availability, in percent, such as 99.95.
        source (Union[Unset, OfferingPromiseSourceEnum]):
        note (Union[Unset, str]):
    """

    offering: UUID
    availability: str
    source: Union[Unset, OfferingPromiseSourceEnum] = UNSET
    note: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        offering = str(self.offering)

        availability = self.availability

        source: Union[Unset, str] = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.value

        note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "offering": offering,
                "availability": availability,
            }
        )
        if source is not UNSET:
            field_dict["source"] = source
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        offering = UUID(d.pop("offering"))

        availability = d.pop("availability")

        _source = d.pop("source", UNSET)
        source: Union[Unset, OfferingPromiseSourceEnum]
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = OfferingPromiseSourceEnum(_source)

        note = d.pop("note", UNSET)

        offering_promise_request = cls(
            offering=offering,
            availability=availability,
            source=source,
            note=note,
        )

        offering_promise_request.additional_properties = d
        return offering_promise_request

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
