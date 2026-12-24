from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.agent_health import AgentHealth
    from ..models.resource_sync_progress import ResourceSyncProgress


T = TypeVar("T", bound="OfferingDeliveryHealth")


@_attrs_define
class OfferingDeliveryHealth:
    """
    Attributes:
        offering_uuid (str):
        offering_name (str):
        customer_name (str):
        flags_not_applied (int): Resources whose reported QoS disagrees with paused or downscaled.
        never_confirmed (int): Resources asked to sync again whose last sync is over a day old.
        not_verifiable (int): Paused or downscaled resources whose QoS the offering does not set, so whether it was
            applied cannot be told.
        agents (list['AgentHealth']):
        has_problems (bool):
        takes_resource_messages (bool): Whether a site agent of the offering is on a queue that resource messages reach,
            so that a pull of one of its resources is heard.
        takes_sync_requests (bool): Whether a site agent of the offering receives requests to synchronize all of its
            resources.
        sync (ResourceSyncProgress):
    """

    offering_uuid: str
    offering_name: str
    customer_name: str
    flags_not_applied: int
    never_confirmed: int
    not_verifiable: int
    agents: list["AgentHealth"]
    has_problems: bool
    takes_resource_messages: bool
    takes_sync_requests: bool
    sync: "ResourceSyncProgress"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        offering_uuid = self.offering_uuid

        offering_name = self.offering_name

        customer_name = self.customer_name

        flags_not_applied = self.flags_not_applied

        never_confirmed = self.never_confirmed

        not_verifiable = self.not_verifiable

        agents = []
        for agents_item_data in self.agents:
            agents_item = agents_item_data.to_dict()
            agents.append(agents_item)

        has_problems = self.has_problems

        takes_resource_messages = self.takes_resource_messages

        takes_sync_requests = self.takes_sync_requests

        sync = self.sync.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "offering_uuid": offering_uuid,
                "offering_name": offering_name,
                "customer_name": customer_name,
                "flags_not_applied": flags_not_applied,
                "never_confirmed": never_confirmed,
                "not_verifiable": not_verifiable,
                "agents": agents,
                "has_problems": has_problems,
                "takes_resource_messages": takes_resource_messages,
                "takes_sync_requests": takes_sync_requests,
                "sync": sync,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.agent_health import AgentHealth
        from ..models.resource_sync_progress import ResourceSyncProgress

        d = dict(src_dict)
        offering_uuid = d.pop("offering_uuid")

        offering_name = d.pop("offering_name")

        customer_name = d.pop("customer_name")

        flags_not_applied = d.pop("flags_not_applied")

        never_confirmed = d.pop("never_confirmed")

        not_verifiable = d.pop("not_verifiable")

        agents = []
        _agents = d.pop("agents")
        for agents_item_data in _agents:
            agents_item = AgentHealth.from_dict(agents_item_data)

            agents.append(agents_item)

        has_problems = d.pop("has_problems")

        takes_resource_messages = d.pop("takes_resource_messages")

        takes_sync_requests = d.pop("takes_sync_requests")

        sync = ResourceSyncProgress.from_dict(d.pop("sync"))

        offering_delivery_health = cls(
            offering_uuid=offering_uuid,
            offering_name=offering_name,
            customer_name=customer_name,
            flags_not_applied=flags_not_applied,
            never_confirmed=never_confirmed,
            not_verifiable=not_verifiable,
            agents=agents,
            has_problems=has_problems,
            takes_resource_messages=takes_resource_messages,
            takes_sync_requests=takes_sync_requests,
            sync=sync,
        )

        offering_delivery_health.additional_properties = d
        return offering_delivery_health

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
