import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

T = TypeVar("T", bound="ServerComponentUsage")


@_attrs_define
class ServerComponentUsage:
    """
    Attributes:
        uuid (UUID):
        server_id (str): Server ID in Nova.
        server_name (str): Name of the server when it was last billed.
        usage (str):
        resource_uuid (UUID):
        plan_uuid (Union[None, UUID]):
        component_type (str):
        measured_unit (str):
        billing_period (datetime.date):
    """

    uuid: UUID
    server_id: str
    server_name: str
    usage: str
    resource_uuid: UUID
    plan_uuid: Union[None, UUID]
    component_type: str
    measured_unit: str
    billing_period: datetime.date
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = str(self.uuid)

        server_id = self.server_id

        server_name = self.server_name

        usage = self.usage

        resource_uuid = str(self.resource_uuid)

        plan_uuid: Union[None, str]
        if isinstance(self.plan_uuid, UUID):
            plan_uuid = str(self.plan_uuid)
        else:
            plan_uuid = self.plan_uuid

        component_type = self.component_type

        measured_unit = self.measured_unit

        billing_period = self.billing_period.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "server_id": server_id,
                "server_name": server_name,
                "usage": usage,
                "resource_uuid": resource_uuid,
                "plan_uuid": plan_uuid,
                "component_type": component_type,
                "measured_unit": measured_unit,
                "billing_period": billing_period,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        server_id = d.pop("server_id")

        server_name = d.pop("server_name")

        usage = d.pop("usage")

        resource_uuid = UUID(d.pop("resource_uuid"))

        def _parse_plan_uuid(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                plan_uuid_type_0 = UUID(data)

                return plan_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        plan_uuid = _parse_plan_uuid(d.pop("plan_uuid"))

        component_type = d.pop("component_type")

        measured_unit = d.pop("measured_unit")

        billing_period = isoparse(d.pop("billing_period")).date()

        server_component_usage = cls(
            uuid=uuid,
            server_id=server_id,
            server_name=server_name,
            usage=usage,
            resource_uuid=resource_uuid,
            plan_uuid=plan_uuid,
            component_type=component_type,
            measured_unit=measured_unit,
            billing_period=billing_period,
        )

        server_component_usage.additional_properties = d
        return server_component_usage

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
