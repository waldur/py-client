from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dr_recovery_gap_kind_enum import DRRecoveryGapKindEnum

T = TypeVar("T", bound="DRRecoveryGap")


@_attrs_define
class DRRecoveryGap:
    """
    Attributes:
        kind (DRRecoveryGapKindEnum):
        subject (str):
        detail (str):
    """

    kind: DRRecoveryGapKindEnum
    subject: str
    detail: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        subject = self.subject

        detail = self.detail

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "subject": subject,
                "detail": detail,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = DRRecoveryGapKindEnum(d.pop("kind"))

        subject = d.pop("subject")

        detail = d.pop("detail")

        dr_recovery_gap = cls(
            kind=kind,
            subject=subject,
            detail=detail,
        )

        dr_recovery_gap.additional_properties = d
        return dr_recovery_gap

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
