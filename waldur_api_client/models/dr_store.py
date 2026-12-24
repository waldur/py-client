import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.dr_store_encryption_enum import DRStoreEncryptionEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="DRStore")


@_attrs_define
class DRStore:
    """
    Attributes:
        url (str):
        uuid (UUID):
        name (str):
        customer (UUID):
        endpoint (str):
        bucket (str):
        access_key (str): Shown only to those who may change the organization's infosystems.
        created (datetime.datetime):
        modified (datetime.datetime):
        region (Union[Unset, str]):
        verify_ssl (Union[Unset, bool]):
        encryption (Union[Unset, DRStoreEncryptionEnum]):
        object_lock_days (Union[None, Unset, int]):
    """

    url: str
    uuid: UUID
    name: str
    customer: UUID
    endpoint: str
    bucket: str
    access_key: str
    created: datetime.datetime
    modified: datetime.datetime
    region: Union[Unset, str] = UNSET
    verify_ssl: Union[Unset, bool] = UNSET
    encryption: Union[Unset, DRStoreEncryptionEnum] = UNSET
    object_lock_days: Union[None, Unset, int] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        uuid = str(self.uuid)

        name = self.name

        customer = str(self.customer)

        endpoint = self.endpoint

        bucket = self.bucket

        access_key = self.access_key

        created = self.created.isoformat()

        modified = self.modified.isoformat()

        region = self.region

        verify_ssl = self.verify_ssl

        encryption: Union[Unset, str] = UNSET
        if not isinstance(self.encryption, Unset):
            encryption = self.encryption.value

        object_lock_days: Union[None, Unset, int]
        if isinstance(self.object_lock_days, Unset):
            object_lock_days = UNSET
        else:
            object_lock_days = self.object_lock_days

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "url": url,
                "uuid": uuid,
                "name": name,
                "customer": customer,
                "endpoint": endpoint,
                "bucket": bucket,
                "access_key": access_key,
                "created": created,
                "modified": modified,
            }
        )
        if region is not UNSET:
            field_dict["region"] = region
        if verify_ssl is not UNSET:
            field_dict["verify_ssl"] = verify_ssl
        if encryption is not UNSET:
            field_dict["encryption"] = encryption
        if object_lock_days is not UNSET:
            field_dict["object_lock_days"] = object_lock_days

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        url = d.pop("url")

        uuid = UUID(d.pop("uuid"))

        name = d.pop("name")

        customer = UUID(d.pop("customer"))

        endpoint = d.pop("endpoint")

        bucket = d.pop("bucket")

        access_key = d.pop("access_key")

        created = isoparse(d.pop("created"))

        modified = isoparse(d.pop("modified"))

        region = d.pop("region", UNSET)

        verify_ssl = d.pop("verify_ssl", UNSET)

        _encryption = d.pop("encryption", UNSET)
        encryption: Union[Unset, DRStoreEncryptionEnum]
        if isinstance(_encryption, Unset):
            encryption = UNSET
        else:
            encryption = DRStoreEncryptionEnum(_encryption)

        def _parse_object_lock_days(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        object_lock_days = _parse_object_lock_days(d.pop("object_lock_days", UNSET))

        dr_store = cls(
            url=url,
            uuid=uuid,
            name=name,
            customer=customer,
            endpoint=endpoint,
            bucket=bucket,
            access_key=access_key,
            created=created,
            modified=modified,
            region=region,
            verify_ssl=verify_ssl,
            encryption=encryption,
            object_lock_days=object_lock_days,
        )

        dr_store.additional_properties = d
        return dr_store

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
