import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.contract_state_enum import ContractStateEnum

if TYPE_CHECKING:
    from ..models.expert_assignment import ExpertAssignment


T = TypeVar("T", bound="ExpertContractRow")


@_attrs_define
class ExpertContractRow:
    """
    Attributes:
        user_uuid (UUID):
        user_full_name (str):
        user_email (str):
        round_uuid (Union[None, UUID]):
        round_name (Union[None, str]):
        assignments (list['ExpertAssignment']):
        contract_state (ContractStateEnum):
        pending (bool): The expert's assignments here wait for a signed contract and give no access yet.
        contract_uuid (Union[None, UUID]):
        contract_round_uuid (Union[None, UUID]):
        expert_signed_on (Union[None, datetime.date]):
        ju_signed_on (Union[None, datetime.date]):
        signed_on (Union[None, datetime.date]):
        reference (Union[None, str]):
    """

    user_uuid: UUID
    user_full_name: str
    user_email: str
    round_uuid: Union[None, UUID]
    round_name: Union[None, str]
    assignments: list["ExpertAssignment"]
    contract_state: ContractStateEnum
    pending: bool
    contract_uuid: Union[None, UUID]
    contract_round_uuid: Union[None, UUID]
    expert_signed_on: Union[None, datetime.date]
    ju_signed_on: Union[None, datetime.date]
    signed_on: Union[None, datetime.date]
    reference: Union[None, str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        user_uuid = str(self.user_uuid)

        user_full_name = self.user_full_name

        user_email = self.user_email

        round_uuid: Union[None, str]
        if isinstance(self.round_uuid, UUID):
            round_uuid = str(self.round_uuid)
        else:
            round_uuid = self.round_uuid

        round_name: Union[None, str]
        round_name = self.round_name

        assignments = []
        for assignments_item_data in self.assignments:
            assignments_item = assignments_item_data.to_dict()
            assignments.append(assignments_item)

        contract_state = self.contract_state.value

        pending = self.pending

        contract_uuid: Union[None, str]
        if isinstance(self.contract_uuid, UUID):
            contract_uuid = str(self.contract_uuid)
        else:
            contract_uuid = self.contract_uuid

        contract_round_uuid: Union[None, str]
        if isinstance(self.contract_round_uuid, UUID):
            contract_round_uuid = str(self.contract_round_uuid)
        else:
            contract_round_uuid = self.contract_round_uuid

        expert_signed_on: Union[None, str]
        if isinstance(self.expert_signed_on, datetime.date):
            expert_signed_on = self.expert_signed_on.isoformat()
        else:
            expert_signed_on = self.expert_signed_on

        ju_signed_on: Union[None, str]
        if isinstance(self.ju_signed_on, datetime.date):
            ju_signed_on = self.ju_signed_on.isoformat()
        else:
            ju_signed_on = self.ju_signed_on

        signed_on: Union[None, str]
        if isinstance(self.signed_on, datetime.date):
            signed_on = self.signed_on.isoformat()
        else:
            signed_on = self.signed_on

        reference: Union[None, str]
        reference = self.reference

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "user_uuid": user_uuid,
                "user_full_name": user_full_name,
                "user_email": user_email,
                "round_uuid": round_uuid,
                "round_name": round_name,
                "assignments": assignments,
                "contract_state": contract_state,
                "pending": pending,
                "contract_uuid": contract_uuid,
                "contract_round_uuid": contract_round_uuid,
                "expert_signed_on": expert_signed_on,
                "ju_signed_on": ju_signed_on,
                "signed_on": signed_on,
                "reference": reference,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.expert_assignment import ExpertAssignment

        d = dict(src_dict)
        user_uuid = UUID(d.pop("user_uuid"))

        user_full_name = d.pop("user_full_name")

        user_email = d.pop("user_email")

        def _parse_round_uuid(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                round_uuid_type_0 = UUID(data)

                return round_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        round_uuid = _parse_round_uuid(d.pop("round_uuid"))

        def _parse_round_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        round_name = _parse_round_name(d.pop("round_name"))

        assignments = []
        _assignments = d.pop("assignments")
        for assignments_item_data in _assignments:
            assignments_item = ExpertAssignment.from_dict(assignments_item_data)

            assignments.append(assignments_item)

        contract_state = ContractStateEnum(d.pop("contract_state"))

        pending = d.pop("pending")

        def _parse_contract_uuid(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contract_uuid_type_0 = UUID(data)

                return contract_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        contract_uuid = _parse_contract_uuid(d.pop("contract_uuid"))

        def _parse_contract_round_uuid(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contract_round_uuid_type_0 = UUID(data)

                return contract_round_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        contract_round_uuid = _parse_contract_round_uuid(d.pop("contract_round_uuid"))

        def _parse_expert_signed_on(data: object) -> Union[None, datetime.date]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expert_signed_on_type_0 = isoparse(data).date()

                return expert_signed_on_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.date], data)

        expert_signed_on = _parse_expert_signed_on(d.pop("expert_signed_on"))

        def _parse_ju_signed_on(data: object) -> Union[None, datetime.date]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ju_signed_on_type_0 = isoparse(data).date()

                return ju_signed_on_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.date], data)

        ju_signed_on = _parse_ju_signed_on(d.pop("ju_signed_on"))

        def _parse_signed_on(data: object) -> Union[None, datetime.date]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                signed_on_type_0 = isoparse(data).date()

                return signed_on_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.date], data)

        signed_on = _parse_signed_on(d.pop("signed_on"))

        def _parse_reference(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        reference = _parse_reference(d.pop("reference"))

        expert_contract_row = cls(
            user_uuid=user_uuid,
            user_full_name=user_full_name,
            user_email=user_email,
            round_uuid=round_uuid,
            round_name=round_name,
            assignments=assignments,
            contract_state=contract_state,
            pending=pending,
            contract_uuid=contract_uuid,
            contract_round_uuid=contract_round_uuid,
            expert_signed_on=expert_signed_on,
            ju_signed_on=ju_signed_on,
            signed_on=signed_on,
            reference=reference,
        )

        expert_contract_row.additional_properties = d
        return expert_contract_row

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
