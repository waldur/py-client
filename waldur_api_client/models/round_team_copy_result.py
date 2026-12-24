from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.round_team_copy_skipped import RoundTeamCopySkipped


T = TypeVar("T", bound="RoundTeamCopyResult")


@_attrs_define
class RoundTeamCopyResult:
    """
    Attributes:
        granted (int): How many roles were granted on the round.
        skipped (list['RoundTeamCopySkipped']): The roles of the other round's team not granted on the round, as
            granting them there would be refused.
    """

    granted: int
    skipped: list["RoundTeamCopySkipped"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        granted = self.granted

        skipped = []
        for skipped_item_data in self.skipped:
            skipped_item = skipped_item_data.to_dict()
            skipped.append(skipped_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "granted": granted,
                "skipped": skipped,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.round_team_copy_skipped import RoundTeamCopySkipped

        d = dict(src_dict)
        granted = d.pop("granted")

        skipped = []
        _skipped = d.pop("skipped")
        for skipped_item_data in _skipped:
            skipped_item = RoundTeamCopySkipped.from_dict(skipped_item_data)

            skipped.append(skipped_item)

        round_team_copy_result = cls(
            granted=granted,
            skipped=skipped,
        )

        round_team_copy_result.additional_properties = d
        return round_team_copy_result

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
