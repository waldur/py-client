import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

if TYPE_CHECKING:
    from ..models.agent_configuration_drift_item import AgentConfigurationDriftItem


T = TypeVar("T", bound="AgentConfigurationStatus")


@_attrs_define
class AgentConfigurationStatus:
    """
    Attributes:
        agent_mode (str):
        loaded_version (str): The version the agent process loaded at start.
        current_version (str): The version site_agent_config serves now.
        reported_at (datetime.datetime): When the agent process last reported; one that stopped running stops reporting.
        restart_needed (bool): The agent runs another version than Waldur serves. It keeps it until restarted.
        changes_known (bool): Whether Waldur still holds the loaded version, so that changes lists what changed; false
            for a version it no longer keeps.
        changes (list['AgentConfigurationDriftItem']):
    """

    agent_mode: str
    loaded_version: str
    current_version: str
    reported_at: datetime.datetime
    restart_needed: bool
    changes_known: bool
    changes: list["AgentConfigurationDriftItem"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agent_mode = self.agent_mode

        loaded_version = self.loaded_version

        current_version = self.current_version

        reported_at = self.reported_at.isoformat()

        restart_needed = self.restart_needed

        changes_known = self.changes_known

        changes = []
        for changes_item_data in self.changes:
            changes_item = changes_item_data.to_dict()
            changes.append(changes_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agent_mode": agent_mode,
                "loaded_version": loaded_version,
                "current_version": current_version,
                "reported_at": reported_at,
                "restart_needed": restart_needed,
                "changes_known": changes_known,
                "changes": changes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.agent_configuration_drift_item import AgentConfigurationDriftItem

        d = dict(src_dict)
        agent_mode = d.pop("agent_mode")

        loaded_version = d.pop("loaded_version")

        current_version = d.pop("current_version")

        reported_at = isoparse(d.pop("reported_at"))

        restart_needed = d.pop("restart_needed")

        changes_known = d.pop("changes_known")

        changes = []
        _changes = d.pop("changes")
        for changes_item_data in _changes:
            changes_item = AgentConfigurationDriftItem.from_dict(changes_item_data)

            changes.append(changes_item)

        agent_configuration_status = cls(
            agent_mode=agent_mode,
            loaded_version=loaded_version,
            current_version=current_version,
            reported_at=reported_at,
            restart_needed=restart_needed,
            changes_known=changes_known,
            changes=changes,
        )

        agent_configuration_status.additional_properties = d
        return agent_configuration_status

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
