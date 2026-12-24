from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.charge_enum import ChargeEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceComponent")


@_attrs_define
class ServiceComponent:
    """
    Attributes:
        type_ (str):
        name (str):
        measured_unit (str):
        billing_type (str):
        limit_period (str):
        price (str):
        amount (str):
        quantity (bool): Whether the caller says how much of it.
        charge (ChargeEnum):
        problem (Union[Unset, str]):
    """

    type_: str
    name: str
    measured_unit: str
    billing_type: str
    limit_period: str
    price: str
    amount: str
    quantity: bool
    charge: ChargeEnum
    problem: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        name = self.name

        measured_unit = self.measured_unit

        billing_type = self.billing_type

        limit_period = self.limit_period

        price = self.price

        amount = self.amount

        quantity = self.quantity

        charge = self.charge.value

        problem = self.problem

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "name": name,
                "measured_unit": measured_unit,
                "billing_type": billing_type,
                "limit_period": limit_period,
                "price": price,
                "amount": amount,
                "quantity": quantity,
                "charge": charge,
            }
        )
        if problem is not UNSET:
            field_dict["problem"] = problem

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type")

        name = d.pop("name")

        measured_unit = d.pop("measured_unit")

        billing_type = d.pop("billing_type")

        limit_period = d.pop("limit_period")

        price = d.pop("price")

        amount = d.pop("amount")

        quantity = d.pop("quantity")

        charge = ChargeEnum(d.pop("charge"))

        problem = d.pop("problem", UNSET)

        service_component = cls(
            type_=type_,
            name=name,
            measured_unit=measured_unit,
            billing_type=billing_type,
            limit_period=limit_period,
            price=price,
            amount=amount,
            quantity=quantity,
            charge=charge,
            problem=problem,
        )

        service_component.additional_properties = d
        return service_component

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
