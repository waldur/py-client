import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

if TYPE_CHECKING:
    from ..models.nested_software_target import NestedSoftwareTarget
    from ..models.resolved_software_newer_version import ResolvedSoftwareNewerVersion
    from ..models.software_module import SoftwareModule
    from ..models.software_toolchain import SoftwareToolchain


T = TypeVar("T", bound="ResolvedSoftwareVersion")


@_attrs_define
class ResolvedSoftwareVersion:
    """
    Attributes:
        uuid (UUID):
        version (str):
        module_version (str):
        release_date (Union[None, datetime.date]):
        package_uuid (UUID):
        package_name (str):
        catalog_uuid (UUID):
        catalog_name (str):
        catalog_version (str):
        toolchain (Union['SoftwareToolchain', None]):
        required_modules (list['SoftwareModule']):
        target (Union['NestedSoftwareTarget', None]): Target of this version matching the requested build
        has_gpu_build (bool): Whether any version of the package has a GPU build
        newer_versions (list['ResolvedSoftwareNewerVersion']): Newer versions of the package in the same catalog, newest
            first
    """

    uuid: UUID
    version: str
    module_version: str
    release_date: Union[None, datetime.date]
    package_uuid: UUID
    package_name: str
    catalog_uuid: UUID
    catalog_name: str
    catalog_version: str
    toolchain: Union["SoftwareToolchain", None]
    required_modules: list["SoftwareModule"]
    target: Union["NestedSoftwareTarget", None]
    has_gpu_build: bool
    newer_versions: list["ResolvedSoftwareNewerVersion"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.nested_software_target import NestedSoftwareTarget
        from ..models.software_toolchain import SoftwareToolchain

        uuid = str(self.uuid)

        version = self.version

        module_version = self.module_version

        release_date: Union[None, str]
        if isinstance(self.release_date, datetime.date):
            release_date = self.release_date.isoformat()
        else:
            release_date = self.release_date

        package_uuid = str(self.package_uuid)

        package_name = self.package_name

        catalog_uuid = str(self.catalog_uuid)

        catalog_name = self.catalog_name

        catalog_version = self.catalog_version

        toolchain: Union[None, dict[str, Any]]
        if isinstance(self.toolchain, SoftwareToolchain):
            toolchain = self.toolchain.to_dict()
        else:
            toolchain = self.toolchain

        required_modules = []
        for required_modules_item_data in self.required_modules:
            required_modules_item = required_modules_item_data.to_dict()
            required_modules.append(required_modules_item)

        target: Union[None, dict[str, Any]]
        if isinstance(self.target, NestedSoftwareTarget):
            target = self.target.to_dict()
        else:
            target = self.target

        has_gpu_build = self.has_gpu_build

        newer_versions = []
        for newer_versions_item_data in self.newer_versions:
            newer_versions_item = newer_versions_item_data.to_dict()
            newer_versions.append(newer_versions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "version": version,
                "module_version": module_version,
                "release_date": release_date,
                "package_uuid": package_uuid,
                "package_name": package_name,
                "catalog_uuid": catalog_uuid,
                "catalog_name": catalog_name,
                "catalog_version": catalog_version,
                "toolchain": toolchain,
                "required_modules": required_modules,
                "target": target,
                "has_gpu_build": has_gpu_build,
                "newer_versions": newer_versions,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.nested_software_target import NestedSoftwareTarget
        from ..models.resolved_software_newer_version import ResolvedSoftwareNewerVersion
        from ..models.software_module import SoftwareModule
        from ..models.software_toolchain import SoftwareToolchain

        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        version = d.pop("version")

        module_version = d.pop("module_version")

        def _parse_release_date(data: object) -> Union[None, datetime.date]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                release_date_type_0 = isoparse(data).date()

                return release_date_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.date], data)

        release_date = _parse_release_date(d.pop("release_date"))

        package_uuid = UUID(d.pop("package_uuid"))

        package_name = d.pop("package_name")

        catalog_uuid = UUID(d.pop("catalog_uuid"))

        catalog_name = d.pop("catalog_name")

        catalog_version = d.pop("catalog_version")

        def _parse_toolchain(data: object) -> Union["SoftwareToolchain", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                toolchain_type_1 = SoftwareToolchain.from_dict(data)

                return toolchain_type_1
            except:  # noqa: E722
                pass
            return cast(Union["SoftwareToolchain", None], data)

        toolchain = _parse_toolchain(d.pop("toolchain"))

        required_modules = []
        _required_modules = d.pop("required_modules")
        for required_modules_item_data in _required_modules:
            required_modules_item = SoftwareModule.from_dict(required_modules_item_data)

            required_modules.append(required_modules_item)

        def _parse_target(data: object) -> Union["NestedSoftwareTarget", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                target_type_1 = NestedSoftwareTarget.from_dict(data)

                return target_type_1
            except:  # noqa: E722
                pass
            return cast(Union["NestedSoftwareTarget", None], data)

        target = _parse_target(d.pop("target"))

        has_gpu_build = d.pop("has_gpu_build")

        newer_versions = []
        _newer_versions = d.pop("newer_versions")
        for newer_versions_item_data in _newer_versions:
            newer_versions_item = ResolvedSoftwareNewerVersion.from_dict(newer_versions_item_data)

            newer_versions.append(newer_versions_item)

        resolved_software_version = cls(
            uuid=uuid,
            version=version,
            module_version=module_version,
            release_date=release_date,
            package_uuid=package_uuid,
            package_name=package_name,
            catalog_uuid=catalog_uuid,
            catalog_name=catalog_name,
            catalog_version=catalog_version,
            toolchain=toolchain,
            required_modules=required_modules,
            target=target,
            has_gpu_build=has_gpu_build,
            newer_versions=newer_versions,
        )

        resolved_software_version.additional_properties = d
        return resolved_software_version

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
