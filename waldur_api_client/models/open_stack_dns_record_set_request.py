from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.record_type_enum import RecordTypeEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="OpenStackDnsRecordSetRequest")


@_attrs_define
class OpenStackDnsRecordSetRequest:
    """
    Attributes:
        name (str): Name within the zone: a fully qualified name, a name relative to the zone such as www, or @ for the
            zone itself.
        record_type (RecordTypeEnum):
        records (list[str]): Record data, one entry per record: addresses for A and AAAA, a name for CNAME, quoted text
            for TXT.
        description (Union[Unset, str]):
        ttl (Union[None, Unset, int]): Time to live in seconds; empty uses the zone's
    """

    name: str
    record_type: RecordTypeEnum
    records: list[str]
    description: Union[Unset, str] = UNSET
    ttl: Union[None, Unset, int] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        record_type = self.record_type.value

        records = self.records

        description = self.description

        ttl: Union[None, Unset, int]
        if isinstance(self.ttl, Unset):
            ttl = UNSET
        else:
            ttl = self.ttl

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "record_type": record_type,
                "records": records,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if ttl is not UNSET:
            field_dict["ttl"] = ttl

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        record_type = RecordTypeEnum(d.pop("record_type"))

        records = cast(list[str], d.pop("records"))

        description = d.pop("description", UNSET)

        def _parse_ttl(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        ttl = _parse_ttl(d.pop("ttl", UNSET))

        open_stack_dns_record_set_request = cls(
            name=name,
            record_type=record_type,
            records=records,
            description=description,
            ttl=ttl,
        )

        open_stack_dns_record_set_request.additional_properties = d
        return open_stack_dns_record_set_request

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
