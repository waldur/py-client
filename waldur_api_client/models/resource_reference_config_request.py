from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.resource_reference_scope_enum import ResourceReferenceScopeEnum
from ..models.resource_reference_state_enum import ResourceReferenceStateEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="ResourceReferenceConfigRequest")


@_attrs_define
class ResourceReferenceConfigRequest:
    """
    Attributes:
        offering_uuids (list[UUID]): Offerings whose resources may be referred to; the provider's own.
        scope (Union[Unset, ResourceReferenceScopeEnum]):  Default: ResourceReferenceScopeEnum.PROJECT.
        allowed_states (Union[Unset, list[ResourceReferenceStateEnum]]): Resource states that count. OK when omitted.
        min_count (Union[Unset, int]): Fewest resources to select when any is selected.
        max_count (Union[Unset, int]): Most resources to select. 1 when omitted.
    """

    offering_uuids: list[UUID]
    scope: Union[Unset, ResourceReferenceScopeEnum] = ResourceReferenceScopeEnum.PROJECT
    allowed_states: Union[Unset, list[ResourceReferenceStateEnum]] = UNSET
    min_count: Union[Unset, int] = UNSET
    max_count: Union[Unset, int] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        offering_uuids = []
        for offering_uuids_item_data in self.offering_uuids:
            offering_uuids_item = str(offering_uuids_item_data)
            offering_uuids.append(offering_uuids_item)

        scope: Union[Unset, str] = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope.value

        allowed_states: Union[Unset, list[str]] = UNSET
        if not isinstance(self.allowed_states, Unset):
            allowed_states = []
            for allowed_states_item_data in self.allowed_states:
                allowed_states_item = allowed_states_item_data.value
                allowed_states.append(allowed_states_item)

        min_count = self.min_count

        max_count = self.max_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "offering_uuids": offering_uuids,
            }
        )
        if scope is not UNSET:
            field_dict["scope"] = scope
        if allowed_states is not UNSET:
            field_dict["allowed_states"] = allowed_states
        if min_count is not UNSET:
            field_dict["min_count"] = min_count
        if max_count is not UNSET:
            field_dict["max_count"] = max_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        offering_uuids = []
        _offering_uuids = d.pop("offering_uuids")
        for offering_uuids_item_data in _offering_uuids:
            offering_uuids_item = UUID(offering_uuids_item_data)

            offering_uuids.append(offering_uuids_item)

        _scope = d.pop("scope", UNSET)
        scope: Union[Unset, ResourceReferenceScopeEnum]
        if isinstance(_scope, Unset):
            scope = UNSET
        else:
            scope = ResourceReferenceScopeEnum(_scope)

        allowed_states = []
        _allowed_states = d.pop("allowed_states", UNSET)
        for allowed_states_item_data in _allowed_states or []:
            allowed_states_item = ResourceReferenceStateEnum(allowed_states_item_data)

            allowed_states.append(allowed_states_item)

        min_count = d.pop("min_count", UNSET)

        max_count = d.pop("max_count", UNSET)

        resource_reference_config_request = cls(
            offering_uuids=offering_uuids,
            scope=scope,
            allowed_states=allowed_states,
            min_count=min_count,
            max_count=max_count,
        )

        resource_reference_config_request.additional_properties = d
        return resource_reference_config_request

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
