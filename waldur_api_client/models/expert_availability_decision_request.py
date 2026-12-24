from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.blank_enum import BlankEnum
from ..models.expert_availability_enum import ExpertAvailabilityEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="ExpertAvailabilityDecisionRequest")


@_attrs_define
class ExpertAvailabilityDecisionRequest:
    """
    Attributes:
        round_uuid (UUID): A round of the call.
        user_uuid (UUID): A panel member of the round.
        decision (Union[BlankEnum, ExpertAvailabilityEnum, None]): available or unavailable, over the expert's own
            answer; null or empty leaves it to the expert's answer again.
        note (Union[Unset, str]):
    """

    round_uuid: UUID
    user_uuid: UUID
    decision: Union[BlankEnum, ExpertAvailabilityEnum, None]
    note: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        round_uuid = str(self.round_uuid)

        user_uuid = str(self.user_uuid)

        decision: Union[None, str]
        if isinstance(self.decision, ExpertAvailabilityEnum):
            decision = self.decision.value
        elif isinstance(self.decision, BlankEnum):
            decision = self.decision.value
        else:
            decision = self.decision

        note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "round_uuid": round_uuid,
                "user_uuid": user_uuid,
                "decision": decision,
            }
        )
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        round_uuid = UUID(d.pop("round_uuid"))

        user_uuid = UUID(d.pop("user_uuid"))

        def _parse_decision(data: object) -> Union[BlankEnum, ExpertAvailabilityEnum, None]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decision_type_0 = ExpertAvailabilityEnum(data)

                return decision_type_0
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decision_type_1 = BlankEnum(data)

                return decision_type_1
            except:  # noqa: E722
                pass
            return cast(Union[BlankEnum, ExpertAvailabilityEnum, None], data)

        decision = _parse_decision(d.pop("decision"))

        note = d.pop("note", UNSET)

        expert_availability_decision_request = cls(
            round_uuid=round_uuid,
            user_uuid=user_uuid,
            decision=decision,
            note=note,
        )

        expert_availability_decision_request.additional_properties = d
        return expert_availability_decision_request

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
