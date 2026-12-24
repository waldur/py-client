from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ExpertAvailabilityAnswerRequest")


@_attrs_define
class ExpertAvailabilityAnswerRequest:
    """
    Attributes:
        round_uuid (UUID): The round (cut-off) answered for.
        available (bool):
        note (Union[Unset, str]):
    """

    round_uuid: UUID
    available: bool
    note: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        round_uuid = str(self.round_uuid)

        available = self.available

        note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "round_uuid": round_uuid,
                "available": available,
            }
        )
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        round_uuid = UUID(d.pop("round_uuid"))

        available = d.pop("available")

        note = d.pop("note", UNSET)

        expert_availability_answer_request = cls(
            round_uuid=round_uuid,
            available=available,
            note=note,
        )

        expert_availability_answer_request.additional_properties = d
        return expert_availability_answer_request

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
