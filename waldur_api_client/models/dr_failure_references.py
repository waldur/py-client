from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dr_failure_limit_enum import DRFailureLimitEnum
from ..models.dr_failure_resource_enum import DRFailureResourceEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="DRFailureReferences")


@_attrs_define
class DRFailureReferences:
    """
    Attributes:
        component (Union[Unset, str]):
        artifact (Union[Unset, str]):
        gate (Union[Unset, str]):
        profile (Union[Unset, str]):
        resource (Union[Unset, DRFailureResourceEnum]):
        limit (Union[Unset, DRFailureLimitEnum]):
        incident (Union[Unset, str]):
    """

    component: Union[Unset, str] = UNSET
    artifact: Union[Unset, str] = UNSET
    gate: Union[Unset, str] = UNSET
    profile: Union[Unset, str] = UNSET
    resource: Union[Unset, DRFailureResourceEnum] = UNSET
    limit: Union[Unset, DRFailureLimitEnum] = UNSET
    incident: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        component = self.component

        artifact = self.artifact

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

        dr_failure_references = cls(
            component=component,
            artifact=artifact,
            gate=gate,
            profile=profile,
            resource=resource,
            limit=limit,
            incident=incident,
        )

        dr_failure_references.additional_properties = d
        return dr_failure_references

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
