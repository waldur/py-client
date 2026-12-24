from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.software_availability_item import SoftwareAvailabilityItem


T = TypeVar("T", bound="SoftwareAvailabilityResult")


@_attrs_define
class SoftwareAvailabilityResult:
    """
    Attributes:
        installed (int): Number of versions marked installed
        not_installed (int): Number of versions marked not installed, including by sync
        unmatched (list['SoftwareAvailabilityItem']): Items that name no version of the catalog
    """

    installed: int
    not_installed: int
    unmatched: list["SoftwareAvailabilityItem"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        installed = self.installed

        not_installed = self.not_installed

        unmatched = []
        for unmatched_item_data in self.unmatched:
            unmatched_item = unmatched_item_data.to_dict()
            unmatched.append(unmatched_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "installed": installed,
                "not_installed": not_installed,
                "unmatched": unmatched,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.software_availability_item import SoftwareAvailabilityItem

        d = dict(src_dict)
        installed = d.pop("installed")

        not_installed = d.pop("not_installed")

        unmatched = []
        _unmatched = d.pop("unmatched")
        for unmatched_item_data in _unmatched:
            unmatched_item = SoftwareAvailabilityItem.from_dict(unmatched_item_data)

            unmatched.append(unmatched_item)

        software_availability_result = cls(
            installed=installed,
            not_installed=not_installed,
            unmatched=unmatched,
        )

        software_availability_result.additional_properties = d
        return software_availability_result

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
