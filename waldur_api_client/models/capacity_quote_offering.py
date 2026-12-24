from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.capacity_quote_row import CapacityQuoteRow


T = TypeVar("T", bound="CapacityQuoteOffering")


@_attrs_define
class CapacityQuoteOffering:
    """
    Attributes:
        offering_uuid (str):
        offering_name (str):
        provider_name (str):
        complete (bool): Whether a plan of the offering covers every sizing.
        rows (list['CapacityQuoteRow']):
    """

    offering_uuid: str
    offering_name: str
    provider_name: str
    complete: bool
    rows: list["CapacityQuoteRow"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        offering_uuid = self.offering_uuid

        offering_name = self.offering_name

        provider_name = self.provider_name

        complete = self.complete

        rows = []
        for rows_item_data in self.rows:
            rows_item = rows_item_data.to_dict()
            rows.append(rows_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "offering_uuid": offering_uuid,
                "offering_name": offering_name,
                "provider_name": provider_name,
                "complete": complete,
                "rows": rows,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.capacity_quote_row import CapacityQuoteRow

        d = dict(src_dict)
        offering_uuid = d.pop("offering_uuid")

        offering_name = d.pop("offering_name")

        provider_name = d.pop("provider_name")

        complete = d.pop("complete")

        rows = []
        _rows = d.pop("rows")
        for rows_item_data in _rows:
            rows_item = CapacityQuoteRow.from_dict(rows_item_data)

            rows.append(rows_item)

        capacity_quote_offering = cls(
            offering_uuid=offering_uuid,
            offering_name=offering_name,
            provider_name=provider_name,
            complete=complete,
            rows=rows,
        )

        capacity_quote_offering.additional_properties = d
        return capacity_quote_offering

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
