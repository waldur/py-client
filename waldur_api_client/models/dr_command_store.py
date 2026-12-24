from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="DRCommandStore")


@_attrs_define
class DRCommandStore:
    """
    Attributes:
        uuid (str):
        name (str):
        endpoint (str):
        region (str):
        bucket (str):
        encryption (str):
    """

    uuid: str
    name: str
    endpoint: str
    region: str
    bucket: str
    encryption: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        endpoint = self.endpoint

        region = self.region

        bucket = self.bucket

        encryption = self.encryption

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
                "endpoint": endpoint,
                "region": region,
                "bucket": bucket,
                "encryption": encryption,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        endpoint = d.pop("endpoint")

        region = d.pop("region")

        bucket = d.pop("bucket")

        encryption = d.pop("encryption")

        dr_command_store = cls(
            uuid=uuid,
            name=name,
            endpoint=endpoint,
            region=region,
            bucket=bucket,
            encryption=encryption,
        )

        dr_command_store.additional_properties = d
        return dr_command_store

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
