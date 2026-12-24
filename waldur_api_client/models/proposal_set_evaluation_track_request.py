from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ProposalSetEvaluationTrackRequest")


@_attrs_define
class ProposalSetEvaluationTrackRequest:
    """
    Attributes:
        track (str): Key of the evaluation track the proposal takes from now on.
        reason (str): Why the track changes; recorded on the proposal's log.
    """

    track: str
    reason: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        track = self.track

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "track": track,
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        track = d.pop("track")

        reason = d.pop("reason")

        proposal_set_evaluation_track_request = cls(
            track=track,
            reason=reason,
        )

        proposal_set_evaluation_track_request.additional_properties = d
        return proposal_set_evaluation_track_request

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
