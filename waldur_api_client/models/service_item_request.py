from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.service_item_request_quantities import ServiceItemRequestQuantities


T = TypeVar("T", bound="ServiceItemRequest")


@_attrs_define
class ServiceItemRequest:
    """
    Attributes:
        key (str): The caller's id for the service.
        offering (UUID):
        plan (UUID):
        quantities (Union[Unset, ServiceItemRequestQuantities]): How much of each limit and usage component, by type: a
            limit as ordered, a usage as expected in a month.
    """

    key: str
    offering: UUID
    plan: UUID
    quantities: Union[Unset, "ServiceItemRequestQuantities"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        offering = str(self.offering)

        plan = str(self.plan)

        quantities: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.quantities, Unset):
            quantities = self.quantities.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "offering": offering,
                "plan": plan,
            }
        )
        if quantities is not UNSET:
            field_dict["quantities"] = quantities

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.service_item_request_quantities import ServiceItemRequestQuantities

        d = dict(src_dict)
        key = d.pop("key")

        offering = UUID(d.pop("offering"))

        plan = UUID(d.pop("plan"))

        _quantities = d.pop("quantities", UNSET)
        quantities: Union[Unset, ServiceItemRequestQuantities]
        if isinstance(_quantities, Unset):
            quantities = UNSET
        else:
            quantities = ServiceItemRequestQuantities.from_dict(_quantities)

        service_item_request = cls(
            key=key,
            offering=offering,
            plan=plan,
            quantities=quantities,
        )

        service_item_request.additional_properties = d
        return service_item_request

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
