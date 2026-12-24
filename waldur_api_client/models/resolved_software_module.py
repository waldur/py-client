from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.resolved_software_version import ResolvedSoftwareVersion


T = TypeVar("T", bound="ResolvedSoftwareModule")


@_attrs_define
class ResolvedSoftwareModule:
    """
    Attributes:
        module (str): Module name as requested, without surrounding whitespace
        version (Union['ResolvedSoftwareVersion', None]):
    """

    module: str
    version: Union["ResolvedSoftwareVersion", None]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.resolved_software_version import ResolvedSoftwareVersion

        module = self.module

        version: Union[None, dict[str, Any]]
        if isinstance(self.version, ResolvedSoftwareVersion):
            version = self.version.to_dict()
        else:
            version = self.version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "module": module,
                "version": version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.resolved_software_version import ResolvedSoftwareVersion

        d = dict(src_dict)
        module = d.pop("module")

        def _parse_version(data: object) -> Union["ResolvedSoftwareVersion", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                version_type_1 = ResolvedSoftwareVersion.from_dict(data)

                return version_type_1
            except:  # noqa: E722
                pass
            return cast(Union["ResolvedSoftwareVersion", None], data)

        version = _parse_version(d.pop("version"))

        resolved_software_module = cls(
            module=module,
            version=version,
        )

        resolved_software_module.additional_properties = d
        return resolved_software_module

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
