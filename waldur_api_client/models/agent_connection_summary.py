from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AgentConnectionSummary")


@_attrs_define
class AgentConnectionSummary:
    """
    Attributes:
        total_agents (int): Total number of registered agents
        connected_agents (int): Number of agents with active RMQ connections
        disconnected_agents (int): Number of agents known to have no active connection
        unknown_agents (int): Number of agents whose connection state is unknown because RabbitMQ keeps no statistics;
            counted in neither connected_agents nor disconnected_agents
        consumer_stats_available (bool): False when RabbitMQ lists queues without a consumer count
            (management_agent.disable_metrics_collector, on in the official rabbitmq image): consumer counts and connection
            states are then unknown, not zero
        total_queued_messages (int): Total messages across all agent queues
    """

    total_agents: int
    connected_agents: int
    disconnected_agents: int
    unknown_agents: int
    consumer_stats_available: bool
    total_queued_messages: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        total_agents = self.total_agents

        connected_agents = self.connected_agents

        disconnected_agents = self.disconnected_agents

        unknown_agents = self.unknown_agents

        consumer_stats_available = self.consumer_stats_available

        total_queued_messages = self.total_queued_messages

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "total_agents": total_agents,
                "connected_agents": connected_agents,
                "disconnected_agents": disconnected_agents,
                "unknown_agents": unknown_agents,
                "consumer_stats_available": consumer_stats_available,
                "total_queued_messages": total_queued_messages,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total_agents = d.pop("total_agents")

        connected_agents = d.pop("connected_agents")

        disconnected_agents = d.pop("disconnected_agents")

        unknown_agents = d.pop("unknown_agents")

        consumer_stats_available = d.pop("consumer_stats_available")

        total_queued_messages = d.pop("total_queued_messages")

        agent_connection_summary = cls(
            total_agents=total_agents,
            connected_agents=connected_agents,
            disconnected_agents=disconnected_agents,
            unknown_agents=unknown_agents,
            consumer_stats_available=consumer_stats_available,
            total_queued_messages=total_queued_messages,
        )

        agent_connection_summary.additional_properties = d
        return agent_connection_summary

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
