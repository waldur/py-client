from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dr_gate_kind_enum import DRGateKindEnum
from ..models.dr_gate_operation_enum import DRGateOperationEnum
from ..models.dr_gate_position_enum import DRGatePositionEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.patched_dr_gate_request_secret_names import PatchedDRGateRequestSecretNames


T = TypeVar("T", bound="PatchedDRGateRequest")


@_attrs_define
class PatchedDRGateRequest:
    """
    Attributes:
        environment (Union[Unset, UUID]):
        operation (Union[Unset, DRGateOperationEnum]):
        position (Union[Unset, DRGatePositionEnum]):
        level (Union[None, Unset, int]): Before-level: the boot level the gate stops before, from 2.
        is_enabled (Union[Unset, bool]):
        order (Union[Unset, int]):
        kind (Union[Unset, DRGateKindEnum]):
        title (Union[Unset, str]):
        instructions (Union[Unset, str]): Shown while the recovery waits; Markdown.
        approvals_required (Union[Unset, int]): Approval: how many distinct approvers.
        secret_names (Union[Unset, PatchedDRGateRequestSecretNames]): Secret: names from the policy's secrets; never
            values.
        confirmations_required (Union[Unset, int]): Secret: how many distinct custodians confirm each secret.
        owner_role (Union[Unset, str]): Manual: the role whose holders complete the step; the infosystem's managers when
            empty.
        timeout (Union[None, Unset, str]): How long a recovery waits at the gate: "30m", "24h", "2d" or seconds; a day
            by default. Example: 4h.
    """

    environment: Union[Unset, UUID] = UNSET
    operation: Union[Unset, DRGateOperationEnum] = UNSET
    position: Union[Unset, DRGatePositionEnum] = UNSET
    level: Union[None, Unset, int] = UNSET
    is_enabled: Union[Unset, bool] = UNSET
    order: Union[Unset, int] = UNSET
    kind: Union[Unset, DRGateKindEnum] = UNSET
    title: Union[Unset, str] = UNSET
    instructions: Union[Unset, str] = UNSET
    approvals_required: Union[Unset, int] = UNSET
    secret_names: Union[Unset, "PatchedDRGateRequestSecretNames"] = UNSET
    confirmations_required: Union[Unset, int] = UNSET
    owner_role: Union[Unset, str] = UNSET
    timeout: Union[None, Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        environment: Union[Unset, str] = UNSET
        if not isinstance(self.environment, Unset):
            environment = str(self.environment)

        operation: Union[Unset, str] = UNSET
        if not isinstance(self.operation, Unset):
            operation = self.operation.value

        position: Union[Unset, str] = UNSET
        if not isinstance(self.position, Unset):
            position = self.position.value

        level: Union[None, Unset, int]
        if isinstance(self.level, Unset):
            level = UNSET
        else:
            level = self.level

        is_enabled = self.is_enabled

        order = self.order

        kind: Union[Unset, str] = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        title = self.title

        instructions = self.instructions

        approvals_required = self.approvals_required

        secret_names: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.secret_names, Unset):
            secret_names = self.secret_names.to_dict()

        confirmations_required = self.confirmations_required

        owner_role = self.owner_role

        timeout: Union[None, Unset, str]
        if isinstance(self.timeout, Unset):
            timeout = UNSET
        else:
            timeout = self.timeout

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if environment is not UNSET:
            field_dict["environment"] = environment
        if operation is not UNSET:
            field_dict["operation"] = operation
        if position is not UNSET:
            field_dict["position"] = position
        if level is not UNSET:
            field_dict["level"] = level
        if is_enabled is not UNSET:
            field_dict["is_enabled"] = is_enabled
        if order is not UNSET:
            field_dict["order"] = order
        if kind is not UNSET:
            field_dict["kind"] = kind
        if title is not UNSET:
            field_dict["title"] = title
        if instructions is not UNSET:
            field_dict["instructions"] = instructions
        if approvals_required is not UNSET:
            field_dict["approvals_required"] = approvals_required
        if secret_names is not UNSET:
            field_dict["secret_names"] = secret_names
        if confirmations_required is not UNSET:
            field_dict["confirmations_required"] = confirmations_required
        if owner_role is not UNSET:
            field_dict["owner_role"] = owner_role
        if timeout is not UNSET:
            field_dict["timeout"] = timeout

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.patched_dr_gate_request_secret_names import PatchedDRGateRequestSecretNames

        d = dict(src_dict)
        _environment = d.pop("environment", UNSET)
        environment: Union[Unset, UUID]
        if isinstance(_environment, Unset):
            environment = UNSET
        else:
            environment = UUID(_environment)

        _operation = d.pop("operation", UNSET)
        operation: Union[Unset, DRGateOperationEnum]
        if isinstance(_operation, Unset):
            operation = UNSET
        else:
            operation = DRGateOperationEnum(_operation)

        _position = d.pop("position", UNSET)
        position: Union[Unset, DRGatePositionEnum]
        if isinstance(_position, Unset):
            position = UNSET
        else:
            position = DRGatePositionEnum(_position)

        def _parse_level(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        level = _parse_level(d.pop("level", UNSET))

        is_enabled = d.pop("is_enabled", UNSET)

        order = d.pop("order", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: Union[Unset, DRGateKindEnum]
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = DRGateKindEnum(_kind)

        title = d.pop("title", UNSET)

        instructions = d.pop("instructions", UNSET)

        approvals_required = d.pop("approvals_required", UNSET)

        _secret_names = d.pop("secret_names", UNSET)
        secret_names: Union[Unset, PatchedDRGateRequestSecretNames]
        if isinstance(_secret_names, Unset):
            secret_names = UNSET
        else:
            secret_names = PatchedDRGateRequestSecretNames.from_dict(_secret_names)

        confirmations_required = d.pop("confirmations_required", UNSET)

        owner_role = d.pop("owner_role", UNSET)

        def _parse_timeout(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        timeout = _parse_timeout(d.pop("timeout", UNSET))

        patched_dr_gate_request = cls(
            environment=environment,
            operation=operation,
            position=position,
            level=level,
            is_enabled=is_enabled,
            order=order,
            kind=kind,
            title=title,
            instructions=instructions,
            approvals_required=approvals_required,
            secret_names=secret_names,
            confirmations_required=confirmations_required,
            owner_role=owner_role,
            timeout=timeout,
        )

        patched_dr_gate_request.additional_properties = d
        return patched_dr_gate_request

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
