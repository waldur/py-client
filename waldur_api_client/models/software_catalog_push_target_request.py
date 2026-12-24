from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.software_catalog_push_target_request_metadata import SoftwareCatalogPushTargetRequestMetadata


T = TypeVar("T", bound="SoftwareCatalogPushTargetRequest")


@_attrs_define
class SoftwareCatalogPushTargetRequest:
    """
    Attributes:
        target_type (str):
        target_name (str):
        target_subtype (Union[Unset, str]):  Default: ''.
        location (Union[Unset, str]):  Default: ''.
        metadata (Union[Unset, SoftwareCatalogPushTargetRequestMetadata]):
        gpu_architectures (Union[Unset, list[str]]):
    """

    target_type: str
    target_name: str
    target_subtype: Union[Unset, str] = ""
    location: Union[Unset, str] = ""
    metadata: Union[Unset, "SoftwareCatalogPushTargetRequestMetadata"] = UNSET
    gpu_architectures: Union[Unset, list[str]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        target_type = self.target_type

        target_name = self.target_name

        target_subtype = self.target_subtype

        location = self.location

        metadata: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        gpu_architectures: Union[Unset, list[str]] = UNSET
        if not isinstance(self.gpu_architectures, Unset):
            gpu_architectures = self.gpu_architectures

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "target_type": target_type,
                "target_name": target_name,
            }
        )
        if target_subtype is not UNSET:
            field_dict["target_subtype"] = target_subtype
        if location is not UNSET:
            field_dict["location"] = location
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if gpu_architectures is not UNSET:
            field_dict["gpu_architectures"] = gpu_architectures

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.software_catalog_push_target_request_metadata import SoftwareCatalogPushTargetRequestMetadata

        d = dict(src_dict)
        target_type = d.pop("target_type")

        target_name = d.pop("target_name")

        target_subtype = d.pop("target_subtype", UNSET)

        location = d.pop("location", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: Union[Unset, SoftwareCatalogPushTargetRequestMetadata]
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = SoftwareCatalogPushTargetRequestMetadata.from_dict(_metadata)

        gpu_architectures = cast(list[str], d.pop("gpu_architectures", UNSET))

        software_catalog_push_target_request = cls(
            target_type=target_type,
            target_name=target_name,
            target_subtype=target_subtype,
            location=location,
            metadata=metadata,
            gpu_architectures=gpu_architectures,
        )

        software_catalog_push_target_request.additional_properties = d
        return software_catalog_push_target_request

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
