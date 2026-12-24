import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.dr_operation_state_enum import DROperationStateEnum
from ..models.operation_enum import OperationEnum

if TYPE_CHECKING:
    from ..models.dr_failure import DRFailure
    from ..models.dr_gate_run import DRGateRun
    from ..models.dr_operation_parameters import DROperationParameters
    from ..models.dr_progress_detail import DRProgressDetail
    from ..models.dr_timing import DRTiming


T = TypeVar("T", bound="DROperation")


@_attrs_define
class DROperation:
    """
    Attributes:
        url (str):
        uuid (UUID):
        environment (UUID):
        environment_name (str):
        operation (OperationEnum):
        parameters (DROperationParameters):
        state (DROperationStateEnum):
        stage (str):
        progress_percent (int):
        reason_code (str):
        failure (Union['DRFailure', None]): Why the operation failed or was aborted: its reason code, the cause and what
            it refers to; null otherwise.
        instructions_ref (str):
        last_seq (int):
        requested_by_name (str):
        requested_by_uuid (Union[None, str]):
        progress_detail (Union['DRProgressDetail', None]): What the DR service last said it was doing.
        timing (DRTiming):
        gates (list['DRGateRun']): The gates the recovery has reached, with who has acted.
        claimed_at (Union[None, datetime.datetime]):
        finished_at (Union[None, datetime.datetime]):
        created (datetime.datetime):
        modified (datetime.datetime):
    """

    url: str
    uuid: UUID
    environment: UUID
    environment_name: str
    operation: OperationEnum
    parameters: "DROperationParameters"
    state: DROperationStateEnum
    stage: str
    progress_percent: int
    reason_code: str
    failure: Union["DRFailure", None]
    instructions_ref: str
    last_seq: int
    requested_by_name: str
    requested_by_uuid: Union[None, str]
    progress_detail: Union["DRProgressDetail", None]
    timing: "DRTiming"
    gates: list["DRGateRun"]
    claimed_at: Union[None, datetime.datetime]
    finished_at: Union[None, datetime.datetime]
    created: datetime.datetime
    modified: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.dr_failure import DRFailure
        from ..models.dr_progress_detail import DRProgressDetail

        url = self.url

        uuid = str(self.uuid)

        environment = str(self.environment)

        environment_name = self.environment_name

        operation = self.operation.value

        parameters = self.parameters.to_dict()

        state = self.state.value

        stage = self.stage

        progress_percent = self.progress_percent

        reason_code = self.reason_code

        failure: Union[None, dict[str, Any]]
        if isinstance(self.failure, DRFailure):
            failure = self.failure.to_dict()
        else:
            failure = self.failure

        instructions_ref = self.instructions_ref

        last_seq = self.last_seq

        requested_by_name = self.requested_by_name

        requested_by_uuid: Union[None, str]
        requested_by_uuid = self.requested_by_uuid

        progress_detail: Union[None, dict[str, Any]]
        if isinstance(self.progress_detail, DRProgressDetail):
            progress_detail = self.progress_detail.to_dict()
        else:
            progress_detail = self.progress_detail

        timing = self.timing.to_dict()

        gates = []
        for gates_item_data in self.gates:
            gates_item = gates_item_data.to_dict()
            gates.append(gates_item)

        claimed_at: Union[None, str]
        if isinstance(self.claimed_at, datetime.datetime):
            claimed_at = self.claimed_at.isoformat()
        else:
            claimed_at = self.claimed_at

        finished_at: Union[None, str]
        if isinstance(self.finished_at, datetime.datetime):
            finished_at = self.finished_at.isoformat()
        else:
            finished_at = self.finished_at

        created = self.created.isoformat()

        modified = self.modified.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "url": url,
                "uuid": uuid,
                "environment": environment,
                "environment_name": environment_name,
                "operation": operation,
                "parameters": parameters,
                "state": state,
                "stage": stage,
                "progress_percent": progress_percent,
                "reason_code": reason_code,
                "failure": failure,
                "instructions_ref": instructions_ref,
                "last_seq": last_seq,
                "requested_by_name": requested_by_name,
                "requested_by_uuid": requested_by_uuid,
                "progress_detail": progress_detail,
                "timing": timing,
                "gates": gates,
                "claimed_at": claimed_at,
                "finished_at": finished_at,
                "created": created,
                "modified": modified,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.dr_failure import DRFailure
        from ..models.dr_gate_run import DRGateRun
        from ..models.dr_operation_parameters import DROperationParameters
        from ..models.dr_progress_detail import DRProgressDetail
        from ..models.dr_timing import DRTiming

        d = dict(src_dict)
        url = d.pop("url")

        uuid = UUID(d.pop("uuid"))

        environment = UUID(d.pop("environment"))

        environment_name = d.pop("environment_name")

        operation = OperationEnum(d.pop("operation"))

        parameters = DROperationParameters.from_dict(d.pop("parameters"))

        state = DROperationStateEnum(d.pop("state"))

        stage = d.pop("stage")

        progress_percent = d.pop("progress_percent")

        reason_code = d.pop("reason_code")

        def _parse_failure(data: object) -> Union["DRFailure", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                failure_type_1 = DRFailure.from_dict(data)

                return failure_type_1
            except:  # noqa: E722
                pass
            return cast(Union["DRFailure", None], data)

        failure = _parse_failure(d.pop("failure"))

        instructions_ref = d.pop("instructions_ref")

        last_seq = d.pop("last_seq")

        requested_by_name = d.pop("requested_by_name")

        def _parse_requested_by_uuid(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        requested_by_uuid = _parse_requested_by_uuid(d.pop("requested_by_uuid"))

        def _parse_progress_detail(data: object) -> Union["DRProgressDetail", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                progress_detail_type_1 = DRProgressDetail.from_dict(data)

                return progress_detail_type_1
            except:  # noqa: E722
                pass
            return cast(Union["DRProgressDetail", None], data)

        progress_detail = _parse_progress_detail(d.pop("progress_detail"))

        timing = DRTiming.from_dict(d.pop("timing"))

        gates = []
        _gates = d.pop("gates")
        for gates_item_data in _gates:
            gates_item = DRGateRun.from_dict(gates_item_data)

            gates.append(gates_item)

        def _parse_claimed_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                claimed_at_type_0 = isoparse(data)

                return claimed_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        claimed_at = _parse_claimed_at(d.pop("claimed_at"))

        def _parse_finished_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                finished_at_type_0 = isoparse(data)

                return finished_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        finished_at = _parse_finished_at(d.pop("finished_at"))

        created = isoparse(d.pop("created"))

        modified = isoparse(d.pop("modified"))

        dr_operation = cls(
            url=url,
            uuid=uuid,
            environment=environment,
            environment_name=environment_name,
            operation=operation,
            parameters=parameters,
            state=state,
            stage=stage,
            progress_percent=progress_percent,
            reason_code=reason_code,
            failure=failure,
            instructions_ref=instructions_ref,
            last_seq=last_seq,
            requested_by_name=requested_by_name,
            requested_by_uuid=requested_by_uuid,
            progress_detail=progress_detail,
            timing=timing,
            gates=gates,
            claimed_at=claimed_at,
            finished_at=finished_at,
            created=created,
            modified=modified,
        )

        dr_operation.additional_properties = d
        return dr_operation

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
