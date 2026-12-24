import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.expert_availability_enum import ExpertAvailabilityEnum

if TYPE_CHECKING:
    from ..models.expert_panel_ref import ExpertPanelRef


T = TypeVar("T", bound="ExpertAvailability")


@_attrs_define
class ExpertAvailability:
    """
    Attributes:
        round_uuid (UUID):
        round_name (str):
        round_cutoff_time (Union[None, datetime.datetime]):
        round_lifecycle_state (Union[None, str]):
        call_uuid (UUID):
        call_name (str):
        user_uuid (UUID):
        user_full_name (str):
        panels (list['ExpertPanelRef']): The call's panels the expert chairs or sits on.
        expert_answer (Union[ExpertAvailabilityEnum, None]): The expert's own answer; null until they give one.
        expert_note (str):
        expert_answered_at (Union[None, datetime.datetime]):
        office_decision (Union[ExpertAvailabilityEnum, None]): The call managers' decision, which counts over the
            expert's answer; null while they leave it to the expert.
        office_note (str):
        office_decided_at (Union[None, datetime.datetime]):
        office_decided_by_full_name (Union[None, str]):
        is_available (bool): The decision when made, else the answer: available or not.
    """

    round_uuid: UUID
    round_name: str
    round_cutoff_time: Union[None, datetime.datetime]
    round_lifecycle_state: Union[None, str]
    call_uuid: UUID
    call_name: str
    user_uuid: UUID
    user_full_name: str
    panels: list["ExpertPanelRef"]
    expert_answer: Union[ExpertAvailabilityEnum, None]
    expert_note: str
    expert_answered_at: Union[None, datetime.datetime]
    office_decision: Union[ExpertAvailabilityEnum, None]
    office_note: str
    office_decided_at: Union[None, datetime.datetime]
    office_decided_by_full_name: Union[None, str]
    is_available: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        round_uuid = str(self.round_uuid)

        round_name = self.round_name

        round_cutoff_time: Union[None, str]
        if isinstance(self.round_cutoff_time, datetime.datetime):
            round_cutoff_time = self.round_cutoff_time.isoformat()
        else:
            round_cutoff_time = self.round_cutoff_time

        round_lifecycle_state: Union[None, str]
        round_lifecycle_state = self.round_lifecycle_state

        call_uuid = str(self.call_uuid)

        call_name = self.call_name

        user_uuid = str(self.user_uuid)

        user_full_name = self.user_full_name

        panels = []
        for panels_item_data in self.panels:
            panels_item = panels_item_data.to_dict()
            panels.append(panels_item)

        expert_answer: Union[None, str]
        if isinstance(self.expert_answer, ExpertAvailabilityEnum):
            expert_answer = self.expert_answer.value
        else:
            expert_answer = self.expert_answer

        expert_note = self.expert_note

        expert_answered_at: Union[None, str]
        if isinstance(self.expert_answered_at, datetime.datetime):
            expert_answered_at = self.expert_answered_at.isoformat()
        else:
            expert_answered_at = self.expert_answered_at

        office_decision: Union[None, str]
        if isinstance(self.office_decision, ExpertAvailabilityEnum):
            office_decision = self.office_decision.value
        else:
            office_decision = self.office_decision

        office_note = self.office_note

        office_decided_at: Union[None, str]
        if isinstance(self.office_decided_at, datetime.datetime):
            office_decided_at = self.office_decided_at.isoformat()
        else:
            office_decided_at = self.office_decided_at

        office_decided_by_full_name: Union[None, str]
        office_decided_by_full_name = self.office_decided_by_full_name

        is_available = self.is_available

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "round_uuid": round_uuid,
                "round_name": round_name,
                "round_cutoff_time": round_cutoff_time,
                "round_lifecycle_state": round_lifecycle_state,
                "call_uuid": call_uuid,
                "call_name": call_name,
                "user_uuid": user_uuid,
                "user_full_name": user_full_name,
                "panels": panels,
                "expert_answer": expert_answer,
                "expert_note": expert_note,
                "expert_answered_at": expert_answered_at,
                "office_decision": office_decision,
                "office_note": office_note,
                "office_decided_at": office_decided_at,
                "office_decided_by_full_name": office_decided_by_full_name,
                "is_available": is_available,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.expert_panel_ref import ExpertPanelRef

        d = dict(src_dict)
        round_uuid = UUID(d.pop("round_uuid"))

        round_name = d.pop("round_name")

        def _parse_round_cutoff_time(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                round_cutoff_time_type_0 = isoparse(data)

                return round_cutoff_time_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        round_cutoff_time = _parse_round_cutoff_time(d.pop("round_cutoff_time"))

        def _parse_round_lifecycle_state(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        round_lifecycle_state = _parse_round_lifecycle_state(d.pop("round_lifecycle_state"))

        call_uuid = UUID(d.pop("call_uuid"))

        call_name = d.pop("call_name")

        user_uuid = UUID(d.pop("user_uuid"))

        user_full_name = d.pop("user_full_name")

        panels = []
        _panels = d.pop("panels")
        for panels_item_data in _panels:
            panels_item = ExpertPanelRef.from_dict(panels_item_data)

            panels.append(panels_item)

        def _parse_expert_answer(data: object) -> Union[ExpertAvailabilityEnum, None]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expert_answer_type_0 = ExpertAvailabilityEnum(data)

                return expert_answer_type_0
            except:  # noqa: E722
                pass
            return cast(Union[ExpertAvailabilityEnum, None], data)

        expert_answer = _parse_expert_answer(d.pop("expert_answer"))

        expert_note = d.pop("expert_note")

        def _parse_expert_answered_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expert_answered_at_type_0 = isoparse(data)

                return expert_answered_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        expert_answered_at = _parse_expert_answered_at(d.pop("expert_answered_at"))

        def _parse_office_decision(data: object) -> Union[ExpertAvailabilityEnum, None]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                office_decision_type_0 = ExpertAvailabilityEnum(data)

                return office_decision_type_0
            except:  # noqa: E722
                pass
            return cast(Union[ExpertAvailabilityEnum, None], data)

        office_decision = _parse_office_decision(d.pop("office_decision"))

        office_note = d.pop("office_note")

        def _parse_office_decided_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                office_decided_at_type_0 = isoparse(data)

                return office_decided_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        office_decided_at = _parse_office_decided_at(d.pop("office_decided_at"))

        def _parse_office_decided_by_full_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        office_decided_by_full_name = _parse_office_decided_by_full_name(d.pop("office_decided_by_full_name"))

        is_available = d.pop("is_available")

        expert_availability = cls(
            round_uuid=round_uuid,
            round_name=round_name,
            round_cutoff_time=round_cutoff_time,
            round_lifecycle_state=round_lifecycle_state,
            call_uuid=call_uuid,
            call_name=call_name,
            user_uuid=user_uuid,
            user_full_name=user_full_name,
            panels=panels,
            expert_answer=expert_answer,
            expert_note=expert_note,
            expert_answered_at=expert_answered_at,
            office_decision=office_decision,
            office_note=office_note,
            office_decided_at=office_decided_at,
            office_decided_by_full_name=office_decided_by_full_name,
            is_available=is_available,
        )

        expert_availability.additional_properties = d
        return expert_availability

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
