from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.software_availability_item_request import SoftwareAvailabilityItemRequest


T = TypeVar("T", bound="SetSoftwareAvailabilityRequest")


@_attrs_define
class SetSoftwareAvailabilityRequest:
    """
    Attributes:
        offering_catalog_uuid (UUID): UUID of the offering's catalog link
        items (list['SoftwareAvailabilityItemRequest']):
        sync (Union[Unset, bool]): Mark versions of the catalog absent from items as not installed. Default: False.
        tracks_installation (Union[Unset, bool]): Switch installation tracking on for the link, in the same transaction,
            before recording the items. Default: False.
    """

    offering_catalog_uuid: UUID
    items: list["SoftwareAvailabilityItemRequest"]
    sync: Union[Unset, bool] = False
    tracks_installation: Union[Unset, bool] = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        offering_catalog_uuid = str(self.offering_catalog_uuid)

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        sync = self.sync

        tracks_installation = self.tracks_installation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "offering_catalog_uuid": offering_catalog_uuid,
                "items": items,
            }
        )
        if sync is not UNSET:
            field_dict["sync"] = sync
        if tracks_installation is not UNSET:
            field_dict["tracks_installation"] = tracks_installation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.software_availability_item_request import SoftwareAvailabilityItemRequest

        d = dict(src_dict)
        offering_catalog_uuid = UUID(d.pop("offering_catalog_uuid"))

        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = SoftwareAvailabilityItemRequest.from_dict(items_item_data)

            items.append(items_item)

        sync = d.pop("sync", UNSET)

        tracks_installation = d.pop("tracks_installation", UNSET)

        set_software_availability_request = cls(
            offering_catalog_uuid=offering_catalog_uuid,
            items=items,
            sync=sync,
            tracks_installation=tracks_installation,
        )

        set_software_availability_request.additional_properties = d
        return set_software_availability_request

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
