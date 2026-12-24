from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SoftwareModuleResolveRequest")


@_attrs_define
class SoftwareModuleResolveRequest:
    """
    Attributes:
        offering_uuid (UUID): Offering whose linked software catalogs are searched
        modules (list[str]): Module names in Name/Version form, e.g. GROMACS/2024.1-foss-2023b
        build (Union[Unset, str]): Build the modules ran from: a target location or its trailing part, such as the EESSI
            software subdirectory x86_64/amd/zen3
    """

    offering_uuid: UUID
    modules: list[str]
    build: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        offering_uuid = str(self.offering_uuid)

        modules = self.modules

        build = self.build

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "offering_uuid": offering_uuid,
                "modules": modules,
            }
        )
        if build is not UNSET:
            field_dict["build"] = build

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        offering_uuid = UUID(d.pop("offering_uuid"))

        modules = cast(list[str], d.pop("modules"))

        build = d.pop("build", UNSET)

        software_module_resolve_request = cls(
            offering_uuid=offering_uuid,
            modules=modules,
            build=build,
        )

        software_module_resolve_request.additional_properties = d
        return software_module_resolve_request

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
