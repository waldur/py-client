import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.software_catalog_push_target_request import SoftwareCatalogPushTargetRequest
    from ..models.software_catalog_push_version_request_dependencies_item import (
        SoftwareCatalogPushVersionRequestDependenciesItem,
    )
    from ..models.software_catalog_push_version_request_metadata import SoftwareCatalogPushVersionRequestMetadata


T = TypeVar("T", bound="SoftwareCatalogPushVersionRequest")


@_attrs_define
class SoftwareCatalogPushVersionRequest:
    """
    Attributes:
        version (str):
        module_version (Union[Unset, str]):  Default: ''.
        release_date (Union[None, Unset, datetime.date]):
        dependencies (Union[Unset, list['SoftwareCatalogPushVersionRequestDependenciesItem']]):
        metadata (Union[Unset, SoftwareCatalogPushVersionRequestMetadata]):
        targets (Union[Unset, list['SoftwareCatalogPushTargetRequest']]):
        installed (Union[Unset, bool]): Whether the version is installed for the offering of the push. Recorded only
            when that offering's link tracks installation. Default: True.
    """

    version: str
    module_version: Union[Unset, str] = ""
    release_date: Union[None, Unset, datetime.date] = UNSET
    dependencies: Union[Unset, list["SoftwareCatalogPushVersionRequestDependenciesItem"]] = UNSET
    metadata: Union[Unset, "SoftwareCatalogPushVersionRequestMetadata"] = UNSET
    targets: Union[Unset, list["SoftwareCatalogPushTargetRequest"]] = UNSET
    installed: Union[Unset, bool] = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        module_version = self.module_version

        release_date: Union[None, Unset, str]
        if isinstance(self.release_date, Unset):
            release_date = UNSET
        elif isinstance(self.release_date, datetime.date):
            release_date = self.release_date.isoformat()
        else:
            release_date = self.release_date

        dependencies: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.dependencies, Unset):
            dependencies = []
            for dependencies_item_data in self.dependencies:
                dependencies_item = dependencies_item_data.to_dict()
                dependencies.append(dependencies_item)

        metadata: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        targets: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.targets, Unset):
            targets = []
            for targets_item_data in self.targets:
                targets_item = targets_item_data.to_dict()
                targets.append(targets_item)

        installed = self.installed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "version": version,
            }
        )
        if module_version is not UNSET:
            field_dict["module_version"] = module_version
        if release_date is not UNSET:
            field_dict["release_date"] = release_date
        if dependencies is not UNSET:
            field_dict["dependencies"] = dependencies
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if targets is not UNSET:
            field_dict["targets"] = targets
        if installed is not UNSET:
            field_dict["installed"] = installed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.software_catalog_push_target_request import SoftwareCatalogPushTargetRequest
        from ..models.software_catalog_push_version_request_dependencies_item import (
            SoftwareCatalogPushVersionRequestDependenciesItem,
        )
        from ..models.software_catalog_push_version_request_metadata import SoftwareCatalogPushVersionRequestMetadata

        d = dict(src_dict)
        version = d.pop("version")

        module_version = d.pop("module_version", UNSET)

        def _parse_release_date(data: object) -> Union[None, Unset, datetime.date]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                release_date_type_0 = isoparse(data).date()

                return release_date_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.date], data)

        release_date = _parse_release_date(d.pop("release_date", UNSET))

        dependencies = []
        _dependencies = d.pop("dependencies", UNSET)
        for dependencies_item_data in _dependencies or []:
            dependencies_item = SoftwareCatalogPushVersionRequestDependenciesItem.from_dict(dependencies_item_data)

            dependencies.append(dependencies_item)

        _metadata = d.pop("metadata", UNSET)
        metadata: Union[Unset, SoftwareCatalogPushVersionRequestMetadata]
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = SoftwareCatalogPushVersionRequestMetadata.from_dict(_metadata)

        targets = []
        _targets = d.pop("targets", UNSET)
        for targets_item_data in _targets or []:
            targets_item = SoftwareCatalogPushTargetRequest.from_dict(targets_item_data)

            targets.append(targets_item)

        installed = d.pop("installed", UNSET)

        software_catalog_push_version_request = cls(
            version=version,
            module_version=module_version,
            release_date=release_date,
            dependencies=dependencies,
            metadata=metadata,
            targets=targets,
            installed=installed,
        )

        software_catalog_push_version_request.additional_properties = d
        return software_catalog_push_version_request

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
