from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent_mode_enum import AgentModeEnum

T = TypeVar("T", bound="AgentConfigurationReportRequestRequest")


@_attrs_define
class AgentConfigurationReportRequestRequest:
    """
    Attributes:
        agent_mode (AgentModeEnum):
        configuration_version (str): The version site_agent_config served when the agent loaded it.
    """

    agent_mode: AgentModeEnum
    configuration_version: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agent_mode = self.agent_mode.value

        configuration_version = self.configuration_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agent_mode": agent_mode,
                "configuration_version": configuration_version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent_mode = AgentModeEnum(d.pop("agent_mode"))

        configuration_version = d.pop("configuration_version")

        agent_configuration_report_request_request = cls(
            agent_mode=agent_mode,
            configuration_version=configuration_version,
        )

        agent_configuration_report_request_request.additional_properties = d
        return agent_configuration_report_request_request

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
