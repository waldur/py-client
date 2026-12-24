from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SoftwareAvailabilityItemRequest")


@_attrs_define
class SoftwareAvailabilityItemRequest:
    """
    Attributes:
        installed (bool):
        package (Union[Unset, str]):
        version (Union[Unset, str]):
        module (Union[Unset, str]): Lmod module name, such as GROMACS/2024.1-foss-2023b
    """

    installed: bool
    package: Union[Unset, str] = UNSET
    version: Union[Unset, str] = UNSET
    module: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        installed = self.installed

        package = self.package

        version = self.version

        module = self.module

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "installed": installed,
            }
        )
        if package is not UNSET:
            field_dict["package"] = package
        if version is not UNSET:
            field_dict["version"] = version
        if module is not UNSET:
            field_dict["module"] = module

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        installed = d.pop("installed")

        package = d.pop("package", UNSET)

        version = d.pop("version", UNSET)

        module = d.pop("module", UNSET)

        software_availability_item_request = cls(
            installed=installed,
            package=package,
            version=version,
            module=module,
        )

        software_availability_item_request.additional_properties = d
        return software_availability_item_request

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
