from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.support_enum import SupportEnum

T = TypeVar("T", bound="DRPreflightRow")


@_attrs_define
class DRPreflightRow:
    """
    Attributes:
        area (str):
        item (str):
        support (SupportEnum):
        why (str):
        status (str):
        evidence (str):
    """

    area: str
    item: str
    support: SupportEnum
    why: str
    status: str
    evidence: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        area = self.area

        item = self.item

        support = self.support.value

        why = self.why

        status = self.status

        evidence = self.evidence

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "area": area,
                "item": item,
                "support": support,
                "why": why,
                "status": status,
                "evidence": evidence,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        area = d.pop("area")

        item = d.pop("item")

        support = SupportEnum(d.pop("support"))

        why = d.pop("why")

        status = d.pop("status")

        evidence = d.pop("evidence")

        dr_preflight_row = cls(
            area=area,
            item=item,
            support=support,
            why=why,
            status=status,
            evidence=evidence,
        )

        dr_preflight_row.additional_properties = d
        return dr_preflight_row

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
