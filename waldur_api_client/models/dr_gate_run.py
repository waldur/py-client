import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.dr_gate_kind_enum import DRGateKindEnum
from ..models.dr_gate_operation_enum import DRGateOperationEnum
from ..models.dr_gate_position_enum import DRGatePositionEnum
from ..models.dr_gate_run_state_enum import DRGateRunStateEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dr_gate_confirmation import DRGateConfirmation
    from ..models.dr_gate_viewer import DRGateViewer


T = TypeVar("T", bound="DRGateRun")


@_attrs_define
class DRGateRun:
    """
    Attributes:
        uuid (str):
        gate (str): The gate's id: its uuid.
        title (str):
        kind (DRGateKindEnum):
        operation (DRGateOperationEnum):
        position (DRGatePositionEnum):
        level (Union[None, int]): A before-level gate's boot level.
        instructions (str):
        state (DRGateRunStateEnum):
        opened_at (datetime.datetime):
        deadline (datetime.datetime):
        cleared_at (Union[None, datetime.datetime]):
        waited_seconds (int):
        timeout_seconds (Union[None, int]):
        approvals_given (int):
        approvals_required (int):
        approvers (list[str]):
        confirmations (list['DRGateConfirmation']):
        owner_role (str):
        completed_by (str):
        you (Union[Unset, DRGateViewer]):
    """

    uuid: str
    gate: str
    title: str
    kind: DRGateKindEnum
    operation: DRGateOperationEnum
    position: DRGatePositionEnum
    level: Union[None, int]
    instructions: str
    state: DRGateRunStateEnum
    opened_at: datetime.datetime
    deadline: datetime.datetime
    cleared_at: Union[None, datetime.datetime]
    waited_seconds: int
    timeout_seconds: Union[None, int]
    approvals_given: int
    approvals_required: int
    approvers: list[str]
    confirmations: list["DRGateConfirmation"]
    owner_role: str
    completed_by: str
    you: Union[Unset, "DRGateViewer"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        gate = self.gate

        title = self.title

        kind = self.kind.value

        operation = self.operation.value

        position = self.position.value

        level: Union[None, int]
        level = self.level

        instructions = self.instructions

        state = self.state.value

        opened_at = self.opened_at.isoformat()

        deadline = self.deadline.isoformat()

        cleared_at: Union[None, str]
        if isinstance(self.cleared_at, datetime.datetime):
            cleared_at = self.cleared_at.isoformat()
        else:
            cleared_at = self.cleared_at

        waited_seconds = self.waited_seconds

        timeout_seconds: Union[None, int]
        timeout_seconds = self.timeout_seconds

        approvals_given = self.approvals_given

        approvals_required = self.approvals_required

        approvers = self.approvers

        confirmations = []
        for confirmations_item_data in self.confirmations:
            confirmations_item = confirmations_item_data.to_dict()
            confirmations.append(confirmations_item)

        owner_role = self.owner_role

        completed_by = self.completed_by

        you: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.you, Unset):
            you = self.you.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "gate": gate,
                "title": title,
                "kind": kind,
                "operation": operation,
                "position": position,
                "level": level,
                "instructions": instructions,
                "state": state,
                "opened_at": opened_at,
                "deadline": deadline,
                "cleared_at": cleared_at,
                "waited_seconds": waited_seconds,
                "timeout_seconds": timeout_seconds,
                "approvals_given": approvals_given,
                "approvals_required": approvals_required,
                "approvers": approvers,
                "confirmations": confirmations,
                "owner_role": owner_role,
                "completed_by": completed_by,
            }
        )
        if you is not UNSET:
            field_dict["you"] = you

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.dr_gate_confirmation import DRGateConfirmation
        from ..models.dr_gate_viewer import DRGateViewer

        d = dict(src_dict)
        uuid = d.pop("uuid")

        gate = d.pop("gate")

        title = d.pop("title")

        kind = DRGateKindEnum(d.pop("kind"))

        operation = DRGateOperationEnum(d.pop("operation"))

        position = DRGatePositionEnum(d.pop("position"))

        def _parse_level(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        level = _parse_level(d.pop("level"))

        instructions = d.pop("instructions")

        state = DRGateRunStateEnum(d.pop("state"))

        opened_at = isoparse(d.pop("opened_at"))

        deadline = isoparse(d.pop("deadline"))

        def _parse_cleared_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cleared_at_type_0 = isoparse(data)

                return cleared_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        cleared_at = _parse_cleared_at(d.pop("cleared_at"))

        waited_seconds = d.pop("waited_seconds")

        def _parse_timeout_seconds(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        timeout_seconds = _parse_timeout_seconds(d.pop("timeout_seconds"))

        approvals_given = d.pop("approvals_given")

        approvals_required = d.pop("approvals_required")

        approvers = cast(list[str], d.pop("approvers"))

        confirmations = []
        _confirmations = d.pop("confirmations")
        for confirmations_item_data in _confirmations:
            confirmations_item = DRGateConfirmation.from_dict(confirmations_item_data)

            confirmations.append(confirmations_item)

        owner_role = d.pop("owner_role")

        completed_by = d.pop("completed_by")

        _you = d.pop("you", UNSET)
        you: Union[Unset, DRGateViewer]
        if isinstance(_you, Unset):
            you = UNSET
        else:
            you = DRGateViewer.from_dict(_you)

        dr_gate_run = cls(
            uuid=uuid,
            gate=gate,
            title=title,
            kind=kind,
            operation=operation,
            position=position,
            level=level,
            instructions=instructions,
            state=state,
            opened_at=opened_at,
            deadline=deadline,
            cleared_at=cleared_at,
            waited_seconds=waited_seconds,
            timeout_seconds=timeout_seconds,
            approvals_given=approvals_given,
            approvals_required=approvals_required,
            approvers=approvers,
            confirmations=confirmations,
            owner_role=owner_role,
            completed_by=completed_by,
            you=you,
        )

        dr_gate_run.additional_properties = d
        return dr_gate_run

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
