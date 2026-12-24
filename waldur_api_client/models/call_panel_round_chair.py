from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CallPanelRoundChair")


@_attrs_define
class CallPanelRoundChair:
    """
    Attributes:
        round_uuid (UUID):
        round_name (str):
        chair_uuid (UUID):
        chair_name (str):
    """

    round_uuid: UUID
    round_name: str
    chair_uuid: UUID
    chair_name: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        round_uuid = str(self.round_uuid)

        round_name = self.round_name

        chair_uuid = str(self.chair_uuid)

        chair_name = self.chair_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "round_uuid": round_uuid,
                "round_name": round_name,
                "chair_uuid": chair_uuid,
                "chair_name": chair_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        round_uuid = UUID(d.pop("round_uuid"))

        round_name = d.pop("round_name")

        chair_uuid = UUID(d.pop("chair_uuid"))

        chair_name = d.pop("chair_name")

        call_panel_round_chair = cls(
            round_uuid=round_uuid,
            round_name=round_name,
            chair_uuid=chair_uuid,
            chair_name=chair_name,
        )

        call_panel_round_chair.additional_properties = d
        return call_panel_round_chair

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
