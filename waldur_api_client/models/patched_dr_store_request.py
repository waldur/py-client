from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dr_store_encryption_enum import DRStoreEncryptionEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="PatchedDRStoreRequest")


@_attrs_define
class PatchedDRStoreRequest:
    """
    Attributes:
        name (Union[Unset, str]):
        customer (Union[Unset, UUID]):
        endpoint (Union[Unset, str]):
        bucket (Union[Unset, str]):
        region (Union[Unset, str]):
        access_key (Union[Unset, str]): Shown only to those who may change the organization's infosystems.
        secret_key (Union[Unset, str]):
        verify_ssl (Union[Unset, bool]):
        encryption (Union[Unset, DRStoreEncryptionEnum]):
        object_lock_days (Union[None, Unset, int]):
    """

    name: Union[Unset, str] = UNSET
    customer: Union[Unset, UUID] = UNSET
    endpoint: Union[Unset, str] = UNSET
    bucket: Union[Unset, str] = UNSET
    region: Union[Unset, str] = UNSET
    access_key: Union[Unset, str] = UNSET
    secret_key: Union[Unset, str] = UNSET
    verify_ssl: Union[Unset, bool] = UNSET
    encryption: Union[Unset, DRStoreEncryptionEnum] = UNSET
    object_lock_days: Union[None, Unset, int] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        customer: Union[Unset, str] = UNSET
        if not isinstance(self.customer, Unset):
            customer = str(self.customer)

        endpoint = self.endpoint

        bucket = self.bucket

        region = self.region

        access_key = self.access_key

        secret_key = self.secret_key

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
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if customer is not UNSET:
            field_dict["customer"] = customer
        if endpoint is not UNSET:
            field_dict["endpoint"] = endpoint
        if bucket is not UNSET:
            field_dict["bucket"] = bucket
        if region is not UNSET:
            field_dict["region"] = region
        if access_key is not UNSET:
            field_dict["access_key"] = access_key
        if secret_key is not UNSET:
            field_dict["secret_key"] = secret_key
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
        name = d.pop("name", UNSET)

        _customer = d.pop("customer", UNSET)
        customer: Union[Unset, UUID]
        if isinstance(_customer, Unset):
            customer = UNSET
        else:
            customer = UUID(_customer)

        endpoint = d.pop("endpoint", UNSET)

        bucket = d.pop("bucket", UNSET)

        region = d.pop("region", UNSET)

        access_key = d.pop("access_key", UNSET)

        secret_key = d.pop("secret_key", UNSET)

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

        patched_dr_store_request = cls(
            name=name,
            customer=customer,
            endpoint=endpoint,
            bucket=bucket,
            region=region,
            access_key=access_key,
            secret_key=secret_key,
            verify_ssl=verify_ssl,
            encryption=encryption,
            object_lock_days=object_lock_days,
        )

        patched_dr_store_request.additional_properties = d
        return patched_dr_store_request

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
