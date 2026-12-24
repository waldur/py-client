import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.resource_sync_progress_status_enum import ResourceSyncProgressStatusEnum

T = TypeVar("T", bound="ResourceSyncProgress")


@_attrs_define
class ResourceSyncProgress:
    """
    Attributes:
        status (ResourceSyncProgressStatusEnum):
        total (int): Resources kept in sync.
        synced (int): Resources synced, or created, within the last two hours.
        synced_last_hour (int): Resources the site agent synced within the last hour.
        unconfirmed (int): Resources the site agent was asked to sync and has not confirmed yet.
        due (int): Resources the next periodic runs will ask about.
        last_requested_at (Union[None, datetime.datetime]):
        last_synced_at (Union[None, datetime.datetime]):
    """

    status: ResourceSyncProgressStatusEnum
    total: int
    synced: int
    synced_last_hour: int
    unconfirmed: int
    due: int
    last_requested_at: Union[None, datetime.datetime]
    last_synced_at: Union[None, datetime.datetime]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        total = self.total

        synced = self.synced

        synced_last_hour = self.synced_last_hour

        unconfirmed = self.unconfirmed

        due = self.due

        last_requested_at: Union[None, str]
        if isinstance(self.last_requested_at, datetime.datetime):
            last_requested_at = self.last_requested_at.isoformat()
        else:
            last_requested_at = self.last_requested_at

        last_synced_at: Union[None, str]
        if isinstance(self.last_synced_at, datetime.datetime):
            last_synced_at = self.last_synced_at.isoformat()
        else:
            last_synced_at = self.last_synced_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
                "total": total,
                "synced": synced,
                "synced_last_hour": synced_last_hour,
                "unconfirmed": unconfirmed,
                "due": due,
                "last_requested_at": last_requested_at,
                "last_synced_at": last_synced_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = ResourceSyncProgressStatusEnum(d.pop("status"))

        total = d.pop("total")

        synced = d.pop("synced")

        synced_last_hour = d.pop("synced_last_hour")

        unconfirmed = d.pop("unconfirmed")

        due = d.pop("due")

        def _parse_last_requested_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_requested_at_type_0 = isoparse(data)

                return last_requested_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        last_requested_at = _parse_last_requested_at(d.pop("last_requested_at"))

        def _parse_last_synced_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_synced_at_type_0 = isoparse(data)

                return last_synced_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        last_synced_at = _parse_last_synced_at(d.pop("last_synced_at"))

        resource_sync_progress = cls(
            status=status,
            total=total,
            synced=synced,
            synced_last_hour=synced_last_hour,
            unconfirmed=unconfirmed,
            due=due,
            last_requested_at=last_requested_at,
            last_synced_at=last_synced_at,
        )

        resource_sync_progress.additional_properties = d
        return resource_sync_progress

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
