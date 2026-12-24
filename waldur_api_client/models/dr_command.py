from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dr_command_gate import DRCommandGate
    from ..models.dr_command_manifest import DRCommandManifest
    from ..models.dr_command_parameters import DRCommandParameters
    from ..models.dr_command_store import DRCommandStore


T = TypeVar("T", bound="DRCommand")


@_attrs_define
class DRCommand:
    """
    Attributes:
        protocol_version (str):
        task_id (str):
        environment_id (str):
        operation (str):
        parameters (DRCommandParameters):
        requested_by (str):
        issued_at (str):
        state (str):
        store (Union[Unset, DRCommandStore]):
        manifest (Union[Unset, DRCommandManifest]):
        gates (Union[Unset, list['DRCommandGate']]): recover and validate: each gate of the operation that its manifest
            names, with its state now.
    """

    protocol_version: str
    task_id: str
    environment_id: str
    operation: str
    parameters: "DRCommandParameters"
    requested_by: str
    issued_at: str
    state: str
    store: Union[Unset, "DRCommandStore"] = UNSET
    manifest: Union[Unset, "DRCommandManifest"] = UNSET
    gates: Union[Unset, list["DRCommandGate"]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        protocol_version = self.protocol_version

        task_id = self.task_id

        environment_id = self.environment_id

        operation = self.operation

        parameters = self.parameters.to_dict()

        requested_by = self.requested_by

        issued_at = self.issued_at

        state = self.state

        store: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.store, Unset):
            store = self.store.to_dict()

        manifest: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.manifest, Unset):
            manifest = self.manifest.to_dict()

        gates: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.gates, Unset):
            gates = []
            for gates_item_data in self.gates:
                gates_item = gates_item_data.to_dict()
                gates.append(gates_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "protocolVersion": protocol_version,
                "taskId": task_id,
                "environmentId": environment_id,
                "operation": operation,
                "parameters": parameters,
                "requestedBy": requested_by,
                "issuedAt": issued_at,
                "state": state,
            }
        )
        if store is not UNSET:
            field_dict["store"] = store
        if manifest is not UNSET:
            field_dict["manifest"] = manifest
        if gates is not UNSET:
            field_dict["gates"] = gates

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.dr_command_gate import DRCommandGate
        from ..models.dr_command_manifest import DRCommandManifest
        from ..models.dr_command_parameters import DRCommandParameters
        from ..models.dr_command_store import DRCommandStore

        d = dict(src_dict)
        protocol_version = d.pop("protocolVersion")

        task_id = d.pop("taskId")

        environment_id = d.pop("environmentId")

        operation = d.pop("operation")

        parameters = DRCommandParameters.from_dict(d.pop("parameters"))

        requested_by = d.pop("requestedBy")

        issued_at = d.pop("issuedAt")

        state = d.pop("state")

        _store = d.pop("store", UNSET)
        store: Union[Unset, DRCommandStore]
        if isinstance(_store, Unset):
            store = UNSET
        else:
            store = DRCommandStore.from_dict(_store)

        _manifest = d.pop("manifest", UNSET)
        manifest: Union[Unset, DRCommandManifest]
        if isinstance(_manifest, Unset):
            manifest = UNSET
        else:
            manifest = DRCommandManifest.from_dict(_manifest)

        gates = []
        _gates = d.pop("gates", UNSET)
        for gates_item_data in _gates or []:
            gates_item = DRCommandGate.from_dict(gates_item_data)

            gates.append(gates_item)

        dr_command = cls(
            protocol_version=protocol_version,
            task_id=task_id,
            environment_id=environment_id,
            operation=operation,
            parameters=parameters,
            requested_by=requested_by,
            issued_at=issued_at,
            state=state,
            store=store,
            manifest=manifest,
            gates=gates,
        )

        dr_command.additional_properties = d
        return dr_command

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
