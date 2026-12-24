from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SoftwareCatalogPushResponse")


@_attrs_define
class SoftwareCatalogPushResponse:
    """
    Attributes:
        catalog_uuid (UUID): UUID of the catalog
        offering_catalog_uuid (Union[None, UUID]): UUID of the link between the offering and the catalog, when the push
            names an offering
    """

    catalog_uuid: UUID
    offering_catalog_uuid: Union[None, UUID]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        catalog_uuid = str(self.catalog_uuid)

        offering_catalog_uuid: Union[None, str]
        if isinstance(self.offering_catalog_uuid, UUID):
            offering_catalog_uuid = str(self.offering_catalog_uuid)
        else:
            offering_catalog_uuid = self.offering_catalog_uuid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "catalog_uuid": catalog_uuid,
                "offering_catalog_uuid": offering_catalog_uuid,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        catalog_uuid = UUID(d.pop("catalog_uuid"))

        def _parse_offering_catalog_uuid(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                offering_catalog_uuid_type_0 = UUID(data)

                return offering_catalog_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        offering_catalog_uuid = _parse_offering_catalog_uuid(d.pop("offering_catalog_uuid"))

        software_catalog_push_response = cls(
            catalog_uuid=catalog_uuid,
            offering_catalog_uuid=offering_catalog_uuid,
        )

        software_catalog_push_response.additional_properties = d
        return software_catalog_push_response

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
