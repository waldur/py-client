from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.contract_state_enum import ContractStateEnum
from ..models.expert_availability_enum import ExpertAvailabilityEnum

if TYPE_CHECKING:
    from ..models.panel_assignment_summary_holding import PanelAssignmentSummaryHolding


T = TypeVar("T", bound="PanelAssignmentSummaryExpert")


@_attrs_define
class PanelAssignmentSummaryExpert:
    """
    Attributes:
        user_uuid (UUID):
        full_name (str):
        panel_uuid (UUID):
        panel_name (str):
        is_chair (bool):
        availability (Union[ExpertAvailabilityEnum, None]):
        availability_set_by_office (bool):
        contract_state (ContractStateEnum):
        round_count (int):
        round_lead_count (int):
        round_second_count (int):
        workload_limit (Union[None, int]):
        workload_warning (bool):
        holdings (list['PanelAssignmentSummaryHolding']):
    """

    user_uuid: UUID
    full_name: str
    panel_uuid: UUID
    panel_name: str
    is_chair: bool
    availability: Union[ExpertAvailabilityEnum, None]
    availability_set_by_office: bool
    contract_state: ContractStateEnum
    round_count: int
    round_lead_count: int
    round_second_count: int
    workload_limit: Union[None, int]
    workload_warning: bool
    holdings: list["PanelAssignmentSummaryHolding"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        user_uuid = str(self.user_uuid)

        full_name = self.full_name

        panel_uuid = str(self.panel_uuid)

        panel_name = self.panel_name

        is_chair = self.is_chair

        availability: Union[None, str]
        if isinstance(self.availability, ExpertAvailabilityEnum):
            availability = self.availability.value
        else:
            availability = self.availability

        availability_set_by_office = self.availability_set_by_office

        contract_state = self.contract_state.value

        round_count = self.round_count

        round_lead_count = self.round_lead_count

        round_second_count = self.round_second_count

        workload_limit: Union[None, int]
        workload_limit = self.workload_limit

        workload_warning = self.workload_warning

        holdings = []
        for holdings_item_data in self.holdings:
            holdings_item = holdings_item_data.to_dict()
            holdings.append(holdings_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "user_uuid": user_uuid,
                "full_name": full_name,
                "panel_uuid": panel_uuid,
                "panel_name": panel_name,
                "is_chair": is_chair,
                "availability": availability,
                "availability_set_by_office": availability_set_by_office,
                "contract_state": contract_state,
                "round_count": round_count,
                "round_lead_count": round_lead_count,
                "round_second_count": round_second_count,
                "workload_limit": workload_limit,
                "workload_warning": workload_warning,
                "holdings": holdings,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.panel_assignment_summary_holding import PanelAssignmentSummaryHolding

        d = dict(src_dict)
        user_uuid = UUID(d.pop("user_uuid"))

        full_name = d.pop("full_name")

        panel_uuid = UUID(d.pop("panel_uuid"))

        panel_name = d.pop("panel_name")

        is_chair = d.pop("is_chair")

        def _parse_availability(data: object) -> Union[ExpertAvailabilityEnum, None]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                availability_type_0 = ExpertAvailabilityEnum(data)

                return availability_type_0
            except:  # noqa: E722
                pass
            return cast(Union[ExpertAvailabilityEnum, None], data)

        availability = _parse_availability(d.pop("availability"))

        availability_set_by_office = d.pop("availability_set_by_office")

        contract_state = ContractStateEnum(d.pop("contract_state"))

        round_count = d.pop("round_count")

        round_lead_count = d.pop("round_lead_count")

        round_second_count = d.pop("round_second_count")

        def _parse_workload_limit(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        workload_limit = _parse_workload_limit(d.pop("workload_limit"))

        workload_warning = d.pop("workload_warning")

        holdings = []
        _holdings = d.pop("holdings")
        for holdings_item_data in _holdings:
            holdings_item = PanelAssignmentSummaryHolding.from_dict(holdings_item_data)

            holdings.append(holdings_item)

        panel_assignment_summary_expert = cls(
            user_uuid=user_uuid,
            full_name=full_name,
            panel_uuid=panel_uuid,
            panel_name=panel_name,
            is_chair=is_chair,
            availability=availability,
            availability_set_by_office=availability_set_by_office,
            contract_state=contract_state,
            round_count=round_count,
            round_lead_count=round_lead_count,
            round_second_count=round_second_count,
            workload_limit=workload_limit,
            workload_warning=workload_warning,
            holdings=holdings,
        )

        panel_assignment_summary_expert.additional_properties = d
        return panel_assignment_summary_expert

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
