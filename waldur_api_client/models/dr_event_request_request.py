from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.event_enum import EventEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dr_event_request_request_capture import DREventRequestRequestCapture
    from ..models.dr_event_request_request_checks_item import DREventRequestRequestChecksItem
    from ..models.dr_event_request_request_consistency import DREventRequestRequestConsistency
    from ..models.dr_event_request_request_detail import DREventRequestRequestDetail
    from ..models.dr_event_request_request_index import DREventRequestRequestIndex
    from ..models.dr_event_request_request_levels_item import DREventRequestRequestLevelsItem
    from ..models.dr_event_request_request_report import DREventRequestRequestReport


T = TypeVar("T", bound="DREventRequestRequest")


@_attrs_define
class DREventRequestRequest:
    """
    Attributes:
        protocol_version (str):
        seq (int):
        event (EventEnum):
        task_id (Union[Unset, str]):
        emitted_at (Union[Unset, str]):
        state (Union[Unset, str]):
        stage (Union[Unset, str]):
        progress_percent (Union[Unset, int]):
        instructions_ref (Union[Unset, str]):
        reason_code (Union[Unset, str]):
        revision (Union[Unset, str]):
        size_bytes (Union[Unset, int]):
        index_checksum (Union[Unset, str]):
        package_format_version (Union[Unset, str]):
        index (Union[Unset, DREventRequestRequestIndex]):
        capture (Union[Unset, DREventRequestRequestCapture]):
        consistency (Union[Unset, DREventRequestRequestConsistency]):
        verdict (Union[Unset, str]):
        checks (Union[Unset, list['DREventRequestRequestChecksItem']]):
        executed (Union[Unset, int]):
        levels (Union[Unset, list['DREventRequestRequestLevelsItem']]): validation-summary: level, verdict and
            durationSeconds per check level.
        clone_seconds (Union[Unset, float]):
        torn_down (Union[Unset, bool]):
        report (Union[Unset, DREventRequestRequestReport]): validation-summary: the signed report's path, sha256,
            signatureAlgorithm and publicKeyFingerprint.
        detail (Union[Unset, DREventRequestRequestDetail]): Where the work is: component (manifest name), artifact
            (package path), step, bytesDone/bytesTotal, itemsDone/itemsTotal.
    """

    protocol_version: str
    seq: int
    event: EventEnum
    task_id: Union[Unset, str] = UNSET
    emitted_at: Union[Unset, str] = UNSET
    state: Union[Unset, str] = UNSET
    stage: Union[Unset, str] = UNSET
    progress_percent: Union[Unset, int] = UNSET
    instructions_ref: Union[Unset, str] = UNSET
    reason_code: Union[Unset, str] = UNSET
    revision: Union[Unset, str] = UNSET
    size_bytes: Union[Unset, int] = UNSET
    index_checksum: Union[Unset, str] = UNSET
    package_format_version: Union[Unset, str] = UNSET
    index: Union[Unset, "DREventRequestRequestIndex"] = UNSET
    capture: Union[Unset, "DREventRequestRequestCapture"] = UNSET
    consistency: Union[Unset, "DREventRequestRequestConsistency"] = UNSET
    verdict: Union[Unset, str] = UNSET
    checks: Union[Unset, list["DREventRequestRequestChecksItem"]] = UNSET
    executed: Union[Unset, int] = UNSET
    levels: Union[Unset, list["DREventRequestRequestLevelsItem"]] = UNSET
    clone_seconds: Union[Unset, float] = UNSET
    torn_down: Union[Unset, bool] = UNSET
    report: Union[Unset, "DREventRequestRequestReport"] = UNSET
    detail: Union[Unset, "DREventRequestRequestDetail"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        protocol_version = self.protocol_version

        seq = self.seq

        event = self.event.value

        task_id = self.task_id

        emitted_at = self.emitted_at

        state = self.state

        stage = self.stage

        progress_percent = self.progress_percent

        instructions_ref = self.instructions_ref

        reason_code = self.reason_code

        revision = self.revision

        size_bytes = self.size_bytes

        index_checksum = self.index_checksum

        package_format_version = self.package_format_version

        index: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.index, Unset):
            index = self.index.to_dict()

        capture: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.capture, Unset):
            capture = self.capture.to_dict()

        consistency: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.consistency, Unset):
            consistency = self.consistency.to_dict()

        verdict = self.verdict

        checks: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.checks, Unset):
            checks = []
            for checks_item_data in self.checks:
                checks_item = checks_item_data.to_dict()
                checks.append(checks_item)

        executed = self.executed

        levels: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.levels, Unset):
            levels = []
            for levels_item_data in self.levels:
                levels_item = levels_item_data.to_dict()
                levels.append(levels_item)

        clone_seconds = self.clone_seconds

        torn_down = self.torn_down

        report: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.report, Unset):
            report = self.report.to_dict()

        detail: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.detail, Unset):
            detail = self.detail.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "protocolVersion": protocol_version,
                "seq": seq,
                "event": event,
            }
        )
        if task_id is not UNSET:
            field_dict["taskId"] = task_id
        if emitted_at is not UNSET:
            field_dict["emittedAt"] = emitted_at
        if state is not UNSET:
            field_dict["state"] = state
        if stage is not UNSET:
            field_dict["stage"] = stage
        if progress_percent is not UNSET:
            field_dict["progressPercent"] = progress_percent
        if instructions_ref is not UNSET:
            field_dict["instructionsRef"] = instructions_ref
        if reason_code is not UNSET:
            field_dict["reasonCode"] = reason_code
        if revision is not UNSET:
            field_dict["revision"] = revision
        if size_bytes is not UNSET:
            field_dict["sizeBytes"] = size_bytes
        if index_checksum is not UNSET:
            field_dict["indexChecksum"] = index_checksum
        if package_format_version is not UNSET:
            field_dict["packageFormatVersion"] = package_format_version
        if index is not UNSET:
            field_dict["index"] = index
        if capture is not UNSET:
            field_dict["capture"] = capture
        if consistency is not UNSET:
            field_dict["consistency"] = consistency
        if verdict is not UNSET:
            field_dict["verdict"] = verdict
        if checks is not UNSET:
            field_dict["checks"] = checks
        if executed is not UNSET:
            field_dict["executed"] = executed
        if levels is not UNSET:
            field_dict["levels"] = levels
        if clone_seconds is not UNSET:
            field_dict["cloneSeconds"] = clone_seconds
        if torn_down is not UNSET:
            field_dict["tornDown"] = torn_down
        if report is not UNSET:
            field_dict["report"] = report
        if detail is not UNSET:
            field_dict["detail"] = detail

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.dr_event_request_request_capture import DREventRequestRequestCapture
        from ..models.dr_event_request_request_checks_item import DREventRequestRequestChecksItem
        from ..models.dr_event_request_request_consistency import DREventRequestRequestConsistency
        from ..models.dr_event_request_request_detail import DREventRequestRequestDetail
        from ..models.dr_event_request_request_index import DREventRequestRequestIndex
        from ..models.dr_event_request_request_levels_item import DREventRequestRequestLevelsItem
        from ..models.dr_event_request_request_report import DREventRequestRequestReport

        d = dict(src_dict)
        protocol_version = d.pop("protocolVersion")

        seq = d.pop("seq")

        event = EventEnum(d.pop("event"))

        task_id = d.pop("taskId", UNSET)

        emitted_at = d.pop("emittedAt", UNSET)

        state = d.pop("state", UNSET)

        stage = d.pop("stage", UNSET)

        progress_percent = d.pop("progressPercent", UNSET)

        instructions_ref = d.pop("instructionsRef", UNSET)

        reason_code = d.pop("reasonCode", UNSET)

        revision = d.pop("revision", UNSET)

        size_bytes = d.pop("sizeBytes", UNSET)

        index_checksum = d.pop("indexChecksum", UNSET)

        package_format_version = d.pop("packageFormatVersion", UNSET)

        _index = d.pop("index", UNSET)
        index: Union[Unset, DREventRequestRequestIndex]
        if isinstance(_index, Unset):
            index = UNSET
        else:
            index = DREventRequestRequestIndex.from_dict(_index)

        _capture = d.pop("capture", UNSET)
        capture: Union[Unset, DREventRequestRequestCapture]
        if isinstance(_capture, Unset):
            capture = UNSET
        else:
            capture = DREventRequestRequestCapture.from_dict(_capture)

        _consistency = d.pop("consistency", UNSET)
        consistency: Union[Unset, DREventRequestRequestConsistency]
        if isinstance(_consistency, Unset):
            consistency = UNSET
        else:
            consistency = DREventRequestRequestConsistency.from_dict(_consistency)

        verdict = d.pop("verdict", UNSET)

        checks = []
        _checks = d.pop("checks", UNSET)
        for checks_item_data in _checks or []:
            checks_item = DREventRequestRequestChecksItem.from_dict(checks_item_data)

            checks.append(checks_item)

        executed = d.pop("executed", UNSET)

        levels = []
        _levels = d.pop("levels", UNSET)
        for levels_item_data in _levels or []:
            levels_item = DREventRequestRequestLevelsItem.from_dict(levels_item_data)

            levels.append(levels_item)

        clone_seconds = d.pop("cloneSeconds", UNSET)

        torn_down = d.pop("tornDown", UNSET)

        _report = d.pop("report", UNSET)
        report: Union[Unset, DREventRequestRequestReport]
        if isinstance(_report, Unset):
            report = UNSET
        else:
            report = DREventRequestRequestReport.from_dict(_report)

        _detail = d.pop("detail", UNSET)
        detail: Union[Unset, DREventRequestRequestDetail]
        if isinstance(_detail, Unset):
            detail = UNSET
        else:
            detail = DREventRequestRequestDetail.from_dict(_detail)

        dr_event_request_request = cls(
            protocol_version=protocol_version,
            seq=seq,
            event=event,
            task_id=task_id,
            emitted_at=emitted_at,
            state=state,
            stage=stage,
            progress_percent=progress_percent,
            instructions_ref=instructions_ref,
            reason_code=reason_code,
            revision=revision,
            size_bytes=size_bytes,
            index_checksum=index_checksum,
            package_format_version=package_format_version,
            index=index,
            capture=capture,
            consistency=consistency,
            verdict=verdict,
            checks=checks,
            executed=executed,
            levels=levels,
            clone_seconds=clone_seconds,
            torn_down=torn_down,
            report=report,
            detail=detail,
        )

        dr_event_request_request.additional_properties = d
        return dr_event_request_request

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
