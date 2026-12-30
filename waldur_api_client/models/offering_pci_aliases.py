from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="OfferingPciAliases")


@_attrs_define
class OfferingPciAliases:
    """
    Attributes:
        pci_aliases (list[str]): PCI device aliases, such as GPU models, that flavors of the offering's cloud request.
    """

    pci_aliases: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pci_aliases = self.pci_aliases

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "pci_aliases": pci_aliases,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pci_aliases = cast(list[str], d.pop("pci_aliases"))

        offering_pci_aliases = cls(
            pci_aliases=pci_aliases,
        )

        offering_pci_aliases.additional_properties = d
        return offering_pci_aliases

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
