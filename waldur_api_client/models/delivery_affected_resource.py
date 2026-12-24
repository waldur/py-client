import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.delivery_problem_enum import DeliveryProblemEnum

T = TypeVar("T", bound="DeliveryAffectedResource")


@_attrs_define
class DeliveryAffectedResource:
    """
    Attributes:
        resource_uuid (str):
        resource_name (str):
        backend_id (str):
        project_uuid (str):
        project_name (str):
        customer_uuid (str):
        customer_name (str):
        offering_uuid (str):
        offering_name (str):
        problem (DeliveryProblemEnum):
        reason (str):
        last_sync (datetime.datetime):
    """

    resource_uuid: str
    resource_name: str
    backend_id: str
    project_uuid: str
    project_name: str
    customer_uuid: str
    customer_name: str
    offering_uuid: str
    offering_name: str
    problem: DeliveryProblemEnum
    reason: str
    last_sync: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        resource_uuid = self.resource_uuid

        resource_name = self.resource_name

        backend_id = self.backend_id

        project_uuid = self.project_uuid

        project_name = self.project_name

        customer_uuid = self.customer_uuid

        customer_name = self.customer_name

        offering_uuid = self.offering_uuid

        offering_name = self.offering_name

        problem = self.problem.value

        reason = self.reason

        last_sync = self.last_sync.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "resource_uuid": resource_uuid,
                "resource_name": resource_name,
                "backend_id": backend_id,
                "project_uuid": project_uuid,
                "project_name": project_name,
                "customer_uuid": customer_uuid,
                "customer_name": customer_name,
                "offering_uuid": offering_uuid,
                "offering_name": offering_name,
                "problem": problem,
                "reason": reason,
                "last_sync": last_sync,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        resource_uuid = d.pop("resource_uuid")

        resource_name = d.pop("resource_name")

        backend_id = d.pop("backend_id")

        project_uuid = d.pop("project_uuid")

        project_name = d.pop("project_name")

        customer_uuid = d.pop("customer_uuid")

        customer_name = d.pop("customer_name")

        offering_uuid = d.pop("offering_uuid")

        offering_name = d.pop("offering_name")

        problem = DeliveryProblemEnum(d.pop("problem"))

        reason = d.pop("reason")

        last_sync = isoparse(d.pop("last_sync"))

        delivery_affected_resource = cls(
            resource_uuid=resource_uuid,
            resource_name=resource_name,
            backend_id=backend_id,
            project_uuid=project_uuid,
            project_name=project_name,
            customer_uuid=customer_uuid,
            customer_name=customer_name,
            offering_uuid=offering_uuid,
            offering_name=offering_name,
            problem=problem,
            reason=reason,
            last_sync=last_sync,
        )

        delivery_affected_resource.additional_properties = d
        return delivery_affected_resource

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
