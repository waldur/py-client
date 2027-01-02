from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.record_type_enum import RecordTypeEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="PatchedOpenStackDnsRecordSetRequest")


@_attrs_define
class PatchedOpenStackDnsRecordSetRequest:
    """
    Attributes:
        name (Union[Unset, str]): Name within the zone: a fully qualified name, a name relative to the zone such as www,
            or @ for the zone itself.
        description (Union[Unset, str]):
        record_type (Union[Unset, RecordTypeEnum]):
        records (Union[Unset, list[str]]): Record data, one entry per record: addresses for A and AAAA, a name for
            CNAME, quoted text for TXT.
        ttl (Union[None, Unset, int]): Time to live in seconds; empty uses the zone's
    """

    name: Union[Unset, str] = UNSET
    description: Union[Unset, str] = UNSET
    record_type: Union[Unset, RecordTypeEnum] = UNSET
    records: Union[Unset, list[str]] = UNSET
    ttl: Union[None, Unset, int] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        record_type: Union[Unset, str] = UNSET
        if not isinstance(self.record_type, Unset):
            record_type = self.record_type.value

        records: Union[Unset, list[str]] = UNSET
        if not isinstance(self.records, Unset):
            records = self.records

        ttl: Union[None, Unset, int]
        if isinstance(self.ttl, Unset):
            ttl = UNSET
        else:
            ttl = self.ttl

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if record_type is not UNSET:
            field_dict["record_type"] = record_type
        if records is not UNSET:
            field_dict["records"] = records
        if ttl is not UNSET:
            field_dict["ttl"] = ttl

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        _record_type = d.pop("record_type", UNSET)
        record_type: Union[Unset, RecordTypeEnum]
        if isinstance(_record_type, Unset):
            record_type = UNSET
        else:
            record_type = RecordTypeEnum(_record_type)

        records = cast(list[str], d.pop("records", UNSET))

        def _parse_ttl(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        ttl = _parse_ttl(d.pop("ttl", UNSET))

        patched_open_stack_dns_record_set_request = cls(
            name=name,
            description=description,
            record_type=record_type,
            records=records,
            ttl=ttl,
        )

        patched_open_stack_dns_record_set_request.additional_properties = d
        return patched_open_stack_dns_record_set_request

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
