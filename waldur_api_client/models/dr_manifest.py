from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.dr_manifest_manifest_type_0 import DRManifestManifestType0


T = TypeVar("T", bound="DRManifest")


@_attrs_define
class DRManifest:
    """
    Attributes:
        manifest (Union['DRManifestManifestType0', None]):
        errors (list[str]):
    """

    manifest: Union["DRManifestManifestType0", None]
    errors: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.dr_manifest_manifest_type_0 import DRManifestManifestType0

        manifest: Union[None, dict[str, Any]]
        if isinstance(self.manifest, DRManifestManifestType0):
            manifest = self.manifest.to_dict()
        else:
            manifest = self.manifest

        errors = self.errors

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "manifest": manifest,
                "errors": errors,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.dr_manifest_manifest_type_0 import DRManifestManifestType0

        d = dict(src_dict)

        def _parse_manifest(data: object) -> Union["DRManifestManifestType0", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                manifest_type_0 = DRManifestManifestType0.from_dict(data)

                return manifest_type_0
            except:  # noqa: E722
                pass
            return cast(Union["DRManifestManifestType0", None], data)

        manifest = _parse_manifest(d.pop("manifest"))

        errors = cast(list[str], d.pop("errors"))

        dr_manifest = cls(
            manifest=manifest,
            errors=errors,
        )

        dr_manifest.additional_properties = d
        return dr_manifest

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
