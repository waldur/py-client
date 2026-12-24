import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.offering_promise_source_enum import OfferingPromiseSourceEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="OfferingPromise")


@_attrs_define
class OfferingPromise:
    """
    Attributes:
        url (str):
        uuid (UUID):
        offering (UUID):
        offering_name (str):
        availability (str): The promised availability, in percent, such as 99.95.
        modified (datetime.datetime):
        modified_by_name (Union[None, str]):
        source (Union[Unset, OfferingPromiseSourceEnum]):
        note (Union[Unset, str]):
    """

    url: str
    uuid: UUID
    offering: UUID
    offering_name: str
    availability: str
    modified: datetime.datetime
    modified_by_name: Union[None, str]
    source: Union[Unset, OfferingPromiseSourceEnum] = UNSET
    note: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        uuid = str(self.uuid)

        offering = str(self.offering)

        offering_name = self.offering_name

        availability = self.availability

        modified = self.modified.isoformat()

        modified_by_name: Union[None, str]
        modified_by_name = self.modified_by_name

        source: Union[Unset, str] = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.value

        note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "url": url,
                "uuid": uuid,
                "offering": offering,
                "offering_name": offering_name,
                "availability": availability,
                "modified": modified,
                "modified_by_name": modified_by_name,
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
        url = d.pop("url")

        uuid = UUID(d.pop("uuid"))

        offering = UUID(d.pop("offering"))

        offering_name = d.pop("offering_name")

        availability = d.pop("availability")

        modified = isoparse(d.pop("modified"))

        def _parse_modified_by_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        modified_by_name = _parse_modified_by_name(d.pop("modified_by_name"))

        _source = d.pop("source", UNSET)
        source: Union[Unset, OfferingPromiseSourceEnum]
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = OfferingPromiseSourceEnum(_source)

        note = d.pop("note", UNSET)

        offering_promise = cls(
            url=url,
            uuid=uuid,
            offering=offering,
            offering_name=offering_name,
            availability=availability,
            modified=modified,
            modified_by_name=modified_by_name,
            source=source,
            note=note,
        )

        offering_promise.additional_properties = d
        return offering_promise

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
