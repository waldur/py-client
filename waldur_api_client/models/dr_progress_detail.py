from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dr_failure_cause_enum import DRFailureCauseEnum
from ..models.dr_failure_limit_enum import DRFailureLimitEnum
from ..models.dr_failure_resource_enum import DRFailureResourceEnum
from ..models.step_enum import StepEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="DRProgressDetail")


@_attrs_define
class DRProgressDetail:
    """
    Attributes:
        component (Union[Unset, str]):
        artifact (Union[Unset, str]):
        step (Union[Unset, StepEnum]):
        bytes_done (Union[Unset, int]):
        bytes_total (Union[Unset, int]):
        items_done (Union[Unset, int]):
        items_total (Union[Unset, int]):
        cause (Union[Unset, DRFailureCauseEnum]):
        gate (Union[Unset, str]):
        profile (Union[Unset, str]):
        resource (Union[Unset, DRFailureResourceEnum]):
        limit (Union[Unset, DRFailureLimitEnum]):
        incident (Union[Unset, str]):
    """

    component: Union[Unset, str] = UNSET
    artifact: Union[Unset, str] = UNSET
    step: Union[Unset, StepEnum] = UNSET
    bytes_done: Union[Unset, int] = UNSET
    bytes_total: Union[Unset, int] = UNSET
    items_done: Union[Unset, int] = UNSET
    items_total: Union[Unset, int] = UNSET
    cause: Union[Unset, DRFailureCauseEnum] = UNSET
    gate: Union[Unset, str] = UNSET
    profile: Union[Unset, str] = UNSET
    resource: Union[Unset, DRFailureResourceEnum] = UNSET
    limit: Union[Unset, DRFailureLimitEnum] = UNSET
    incident: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        component = self.component

        artifact = self.artifact

        step: Union[Unset, str] = UNSET
        if not isinstance(self.step, Unset):
            step = self.step.value

        bytes_done = self.bytes_done

        bytes_total = self.bytes_total

        items_done = self.items_done

        items_total = self.items_total

        cause: Union[Unset, str] = UNSET
        if not isinstance(self.cause, Unset):
            cause = self.cause.value

        gate = self.gate

        profile = self.profile

        resource: Union[Unset, str] = UNSET
        if not isinstance(self.resource, Unset):
            resource = self.resource.value

        limit: Union[Unset, str] = UNSET
        if not isinstance(self.limit, Unset):
            limit = self.limit.value

        incident = self.incident

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if component is not UNSET:
            field_dict["component"] = component
        if artifact is not UNSET:
            field_dict["artifact"] = artifact
        if step is not UNSET:
            field_dict["step"] = step
        if bytes_done is not UNSET:
            field_dict["bytesDone"] = bytes_done
        if bytes_total is not UNSET:
            field_dict["bytesTotal"] = bytes_total
        if items_done is not UNSET:
            field_dict["itemsDone"] = items_done
        if items_total is not UNSET:
            field_dict["itemsTotal"] = items_total
        if cause is not UNSET:
            field_dict["cause"] = cause
        if gate is not UNSET:
            field_dict["gate"] = gate
        if profile is not UNSET:
            field_dict["profile"] = profile
        if resource is not UNSET:
            field_dict["resource"] = resource
        if limit is not UNSET:
            field_dict["limit"] = limit
        if incident is not UNSET:
            field_dict["incident"] = incident

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        component = d.pop("component", UNSET)

        artifact = d.pop("artifact", UNSET)

        _step = d.pop("step", UNSET)
        step: Union[Unset, StepEnum]
        if isinstance(_step, Unset):
            step = UNSET
        else:
            step = StepEnum(_step)

        bytes_done = d.pop("bytesDone", UNSET)

        bytes_total = d.pop("bytesTotal", UNSET)

        items_done = d.pop("itemsDone", UNSET)

        items_total = d.pop("itemsTotal", UNSET)

        _cause = d.pop("cause", UNSET)
        cause: Union[Unset, DRFailureCauseEnum]
        if isinstance(_cause, Unset):
            cause = UNSET
        else:
            cause = DRFailureCauseEnum(_cause)

        gate = d.pop("gate", UNSET)

        profile = d.pop("profile", UNSET)

        _resource = d.pop("resource", UNSET)
        resource: Union[Unset, DRFailureResourceEnum]
        if isinstance(_resource, Unset):
            resource = UNSET
        else:
            resource = DRFailureResourceEnum(_resource)

        _limit = d.pop("limit", UNSET)
        limit: Union[Unset, DRFailureLimitEnum]
        if isinstance(_limit, Unset):
            limit = UNSET
        else:
            limit = DRFailureLimitEnum(_limit)

        incident = d.pop("incident", UNSET)

        dr_progress_detail = cls(
            component=component,
            artifact=artifact,
            step=step,
            bytes_done=bytes_done,
            bytes_total=bytes_total,
            items_done=items_done,
            items_total=items_total,
            cause=cause,
            gate=gate,
            profile=profile,
            resource=resource,
            limit=limit,
            incident=incident,
        )

        dr_progress_detail.additional_properties = d
        return dr_progress_detail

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
