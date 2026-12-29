import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

T = TypeVar("T", bound="WebPushSubscription")


@_attrs_define
class WebPushSubscription:
    """
    Attributes:
        uuid (UUID):
        endpoint (str):
        created (datetime.datetime):
        last_seen_at (datetime.datetime):
    """

    uuid: UUID
    endpoint: str
    created: datetime.datetime
    last_seen_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = str(self.uuid)

        endpoint = self.endpoint

        created = self.created.isoformat()

        last_seen_at = self.last_seen_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "endpoint": endpoint,
                "created": created,
                "last_seen_at": last_seen_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        endpoint = d.pop("endpoint")

        created = isoparse(d.pop("created"))

        last_seen_at = isoparse(d.pop("last_seen_at"))

        web_push_subscription = cls(
            uuid=uuid,
            endpoint=endpoint,
            created=created,
            last_seen_at=last_seen_at,
        )

        web_push_subscription.additional_properties = d
        return web_push_subscription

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
