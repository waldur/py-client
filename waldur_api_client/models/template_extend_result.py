from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="TemplateExtendResult")


@_attrs_define
class TemplateExtendResult:
    """
    Attributes:
        added (list[str]):
        kept (list[str]): Functions the environment already has a component of that name for: not added, and the
            template's connections attach to them.
        dependencies (int):
    """

    added: list[str]
    kept: list[str]
    dependencies: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        added = self.added

        kept = self.kept

        dependencies = self.dependencies

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "added": added,
                "kept": kept,
                "dependencies": dependencies,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        added = cast(list[str], d.pop("added"))

        kept = cast(list[str], d.pop("kept"))

        dependencies = d.pop("dependencies")

        template_extend_result = cls(
            added=added,
            kept=kept,
            dependencies=dependencies,
        )

        template_extend_result.additional_properties = d
        return template_extend_result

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
