from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RoundPanelChairsRequest")


@_attrs_define
class RoundPanelChairsRequest:
    """
    Attributes:
        panel_chair (Union[None, UUID, Unset]):
        panel_vice_chair (Union[None, UUID, Unset]):
    """

    panel_chair: Union[None, UUID, Unset] = UNSET
    panel_vice_chair: Union[None, UUID, Unset] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        panel_chair: Union[None, Unset, str]
        if isinstance(self.panel_chair, Unset):
            panel_chair = UNSET
        elif isinstance(self.panel_chair, UUID):
            panel_chair = str(self.panel_chair)
        else:
            panel_chair = self.panel_chair

        panel_vice_chair: Union[None, Unset, str]
        if isinstance(self.panel_vice_chair, Unset):
            panel_vice_chair = UNSET
        elif isinstance(self.panel_vice_chair, UUID):
            panel_vice_chair = str(self.panel_vice_chair)
        else:
            panel_vice_chair = self.panel_vice_chair

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if panel_chair is not UNSET:
            field_dict["panel_chair"] = panel_chair
        if panel_vice_chair is not UNSET:
            field_dict["panel_vice_chair"] = panel_vice_chair

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_panel_chair(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                panel_chair_type_0 = UUID(data)

                return panel_chair_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        panel_chair = _parse_panel_chair(d.pop("panel_chair", UNSET))

        def _parse_panel_vice_chair(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                panel_vice_chair_type_0 = UUID(data)

                return panel_vice_chair_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        panel_vice_chair = _parse_panel_vice_chair(d.pop("panel_vice_chair", UNSET))

        round_panel_chairs_request = cls(
            panel_chair=panel_chair,
            panel_vice_chair=panel_vice_chair,
        )

        round_panel_chairs_request.additional_properties = d
        return round_panel_chairs_request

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
