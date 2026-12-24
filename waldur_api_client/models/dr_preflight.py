from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.dr_preflight_row import DRPreflightRow


T = TypeVar("T", bound="DRPreflight")


@_attrs_define
class DRPreflight:
    """
    Attributes:
        target (str):
        rows (list['DRPreflightRow']):
        blocking (int):
        degraded (int):
        dropped (int):
        unknown (int):
        unverified (int):
    """

    target: str
    rows: list["DRPreflightRow"]
    blocking: int
    degraded: int
    dropped: int
    unknown: int
    unverified: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        target = self.target

        rows = []
        for rows_item_data in self.rows:
            rows_item = rows_item_data.to_dict()
            rows.append(rows_item)

        blocking = self.blocking

        degraded = self.degraded

        dropped = self.dropped

        unknown = self.unknown

        unverified = self.unverified

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "target": target,
                "rows": rows,
                "blocking": blocking,
                "degraded": degraded,
                "dropped": dropped,
                "unknown": unknown,
                "unverified": unverified,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.dr_preflight_row import DRPreflightRow

        d = dict(src_dict)
        target = d.pop("target")

        rows = []
        _rows = d.pop("rows")
        for rows_item_data in _rows:
            rows_item = DRPreflightRow.from_dict(rows_item_data)

            rows.append(rows_item)

        blocking = d.pop("blocking")

        degraded = d.pop("degraded")

        dropped = d.pop("dropped")

        unknown = d.pop("unknown")

        unverified = d.pop("unverified")

        dr_preflight = cls(
            target=target,
            rows=rows,
            blocking=blocking,
            degraded=degraded,
            dropped=dropped,
            unknown=unknown,
            unverified=unverified,
        )

        dr_preflight.additional_properties = d
        return dr_preflight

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
