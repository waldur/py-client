from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RoundDomainPanelChairRequest")


@_attrs_define
class RoundDomainPanelChairRequest:
    """
    Attributes:
        panel (UUID): A panel of the round's call.
        chair (Union[None, UUID]): One of the panel's members; null empties the seat.
    """

    panel: UUID
    chair: Union[None, UUID]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        panel = str(self.panel)

        chair: Union[None, str]
        if isinstance(self.chair, UUID):
            chair = str(self.chair)
        else:
            chair = self.chair

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "panel": panel,
                "chair": chair,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        panel = UUID(d.pop("panel"))

        def _parse_chair(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                chair_type_0 = UUID(data)

                return chair_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        chair = _parse_chair(d.pop("chair"))

        round_domain_panel_chair_request = cls(
            panel=panel,
            chair=chair,
        )

        round_domain_panel_chair_request.additional_properties = d
        return round_domain_panel_chair_request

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
