from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.catalog_type_enum import CatalogTypeEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.software_catalog_push_package_request import SoftwareCatalogPushPackageRequest
    from ..models.software_catalog_push_request_metadata import SoftwareCatalogPushRequestMetadata


T = TypeVar("T", bound="SoftwareCatalogPushRequest")


@_attrs_define
class SoftwareCatalogPushRequest:
    """
    Attributes:
        name (str):
        version (str):
        catalog_type (CatalogTypeEnum):
        packages (list['SoftwareCatalogPushPackageRequest']):
        description (Union[Unset, str]):  Default: ''.
        source_url (Union[Unset, str]):  Default: ''.
        metadata (Union[Unset, SoftwareCatalogPushRequestMetadata]):
        sync (Union[Unset, bool]): Delete packages, versions and targets of the catalog that are absent from this
            payload. Default: False.
        offering_uuid (Union[Unset, UUID]): Offering to link the catalog to, if it is not linked yet. Required unless
            the caller is staff. The catalog is looked up, or created, among those owned by the offering's organization;
            without an offering, among those with no owner.
        tracks_installation (Union[None, Unset, bool]): Whether the offering's link tracks installation. Applied when
            the push loads, together with the installed state of the pushed versions. Requires offering_uuid; unset leaves
            the link as it is. False also deletes the link's recorded installation state.
    """

    name: str
    version: str
    catalog_type: CatalogTypeEnum
    packages: list["SoftwareCatalogPushPackageRequest"]
    description: Union[Unset, str] = ""
    source_url: Union[Unset, str] = ""
    metadata: Union[Unset, "SoftwareCatalogPushRequestMetadata"] = UNSET
    sync: Union[Unset, bool] = False
    offering_uuid: Union[Unset, UUID] = UNSET
    tracks_installation: Union[None, Unset, bool] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        version = self.version

        catalog_type = self.catalog_type.value

        packages = []
        for packages_item_data in self.packages:
            packages_item = packages_item_data.to_dict()
            packages.append(packages_item)

        description = self.description

        source_url = self.source_url

        metadata: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        sync = self.sync

        offering_uuid: Union[Unset, str] = UNSET
        if not isinstance(self.offering_uuid, Unset):
            offering_uuid = str(self.offering_uuid)

        tracks_installation: Union[None, Unset, bool]
        if isinstance(self.tracks_installation, Unset):
            tracks_installation = UNSET
        else:
            tracks_installation = self.tracks_installation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "version": version,
                "catalog_type": catalog_type,
                "packages": packages,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if source_url is not UNSET:
            field_dict["source_url"] = source_url
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if sync is not UNSET:
            field_dict["sync"] = sync
        if offering_uuid is not UNSET:
            field_dict["offering_uuid"] = offering_uuid
        if tracks_installation is not UNSET:
            field_dict["tracks_installation"] = tracks_installation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.software_catalog_push_package_request import SoftwareCatalogPushPackageRequest
        from ..models.software_catalog_push_request_metadata import SoftwareCatalogPushRequestMetadata

        d = dict(src_dict)
        name = d.pop("name")

        version = d.pop("version")

        catalog_type = CatalogTypeEnum(d.pop("catalog_type"))

        packages = []
        _packages = d.pop("packages")
        for packages_item_data in _packages:
            packages_item = SoftwareCatalogPushPackageRequest.from_dict(packages_item_data)

            packages.append(packages_item)

        description = d.pop("description", UNSET)

        source_url = d.pop("source_url", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: Union[Unset, SoftwareCatalogPushRequestMetadata]
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = SoftwareCatalogPushRequestMetadata.from_dict(_metadata)

        sync = d.pop("sync", UNSET)

        _offering_uuid = d.pop("offering_uuid", UNSET)
        offering_uuid: Union[Unset, UUID]
        if isinstance(_offering_uuid, Unset):
            offering_uuid = UNSET
        else:
            offering_uuid = UUID(_offering_uuid)

        def _parse_tracks_installation(data: object) -> Union[None, Unset, bool]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, bool], data)

        tracks_installation = _parse_tracks_installation(d.pop("tracks_installation", UNSET))

        software_catalog_push_request = cls(
            name=name,
            version=version,
            catalog_type=catalog_type,
            packages=packages,
            description=description,
            source_url=source_url,
            metadata=metadata,
            sync=sync,
            offering_uuid=offering_uuid,
            tracks_installation=tracks_installation,
        )

        software_catalog_push_request.additional_properties = d
        return software_catalog_push_request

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
