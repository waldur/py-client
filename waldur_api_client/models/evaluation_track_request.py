from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EvaluationTrackRequest")


@_attrs_define
class EvaluationTrackRequest:
    """
    Attributes:
        name (str):
        key (Union[Unset, str]): Identifier of the track; derived from its name when left out.
        is_default (Union[Unset, bool]): The track of a proposal nobody picks one for.
        for_resubmissions (Union[Unset, bool]): The track of a proposal nobody picks one for, once it is confirmed to
            resubmit an earlier one.
        priority (Union[Unset, int]): The track's proposals come before those of a track with a higher number or none,
            in the round's ranking and in the allocation in submission order. Left out when the track has none.
    """

    name: str
    key: Union[Unset, str] = UNSET
    is_default: Union[Unset, bool] = UNSET
    for_resubmissions: Union[Unset, bool] = UNSET
    priority: Union[Unset, int] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        key = self.key

        is_default = self.is_default

        for_resubmissions = self.for_resubmissions

        priority = self.priority

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if key is not UNSET:
            field_dict["key"] = key
        if is_default is not UNSET:
            field_dict["is_default"] = is_default
        if for_resubmissions is not UNSET:
            field_dict["for_resubmissions"] = for_resubmissions
        if priority is not UNSET:
            field_dict["priority"] = priority

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        key = d.pop("key", UNSET)

        is_default = d.pop("is_default", UNSET)

        for_resubmissions = d.pop("for_resubmissions", UNSET)

        priority = d.pop("priority", UNSET)

        evaluation_track_request = cls(
            name=name,
            key=key,
            is_default=is_default,
            for_resubmissions=for_resubmissions,
            priority=priority,
        )

        evaluation_track_request.additional_properties = d
        return evaluation_track_request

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
