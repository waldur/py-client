from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.offering_promise_source_enum import OfferingPromiseSourceEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="PatchedOfferingPromiseRequest")


@_attrs_define
class PatchedOfferingPromiseRequest:
    """
    Attributes:
        offering (Union[Unset, UUID]):
        availability (Union[Unset, str]): The promised availability, in percent, such as 99.95.
        source (Union[Unset, OfferingPromiseSourceEnum]):
        note (Union[Unset, str]):
    """

    offering: Union[Unset, UUID] = UNSET
    availability: Union[Unset, str] = UNSET
    source: Union[Unset, OfferingPromiseSourceEnum] = UNSET
    note: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        offering: Union[Unset, str] = UNSET
        if not isinstance(self.offering, Unset):
            offering = str(self.offering)

        availability = self.availability

        source: Union[Unset, str] = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.value

        note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if offering is not UNSET:
            field_dict["offering"] = offering
        if availability is not UNSET:
            field_dict["availability"] = availability
        if source is not UNSET:
            field_dict["source"] = source
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _offering = d.pop("offering", UNSET)
        offering: Union[Unset, UUID]
        if isinstance(_offering, Unset):
            offering = UNSET
        else:
            offering = UUID(_offering)

        availability = d.pop("availability", UNSET)

        _source = d.pop("source", UNSET)
        source: Union[Unset, OfferingPromiseSourceEnum]
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = OfferingPromiseSourceEnum(_source)

        note = d.pop("note", UNSET)

        patched_offering_promise_request = cls(
            offering=offering,
            availability=availability,
            source=source,
            note=note,
        )

        patched_offering_promise_request.additional_properties = d
        return patched_offering_promise_request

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
