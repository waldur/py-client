from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.environment_kind_enum import EnvironmentKindEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="CostPlanEnvironmentRequest")


@_attrs_define
class CostPlanEnvironmentRequest:
    """
    Attributes:
        key (str): The caller's id for the environment: exclusions name it.
        kind (EnvironmentKindEnum):
        name (Union[Unset, str]):
        scale (Union[None, Unset, str]): The environment's sizing as a share of production's, 1 being the same; the
            environment kind's own if empty.
        one_of_each (Union[None, Unset, bool]): Whether the environment runs one of each function instead of as many as
            production; the environment kind's own if empty.
    """

    key: str
    kind: EnvironmentKindEnum
    name: Union[Unset, str] = UNSET
    scale: Union[None, Unset, str] = UNSET
    one_of_each: Union[None, Unset, bool] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        kind = self.kind.value

        name = self.name

        scale: Union[None, Unset, str]
        if isinstance(self.scale, Unset):
            scale = UNSET
        else:
            scale = self.scale

        one_of_each: Union[None, Unset, bool]
        if isinstance(self.one_of_each, Unset):
            one_of_each = UNSET
        else:
            one_of_each = self.one_of_each

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "kind": kind,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if scale is not UNSET:
            field_dict["scale"] = scale
        if one_of_each is not UNSET:
            field_dict["one_of_each"] = one_of_each

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        kind = EnvironmentKindEnum(d.pop("kind"))

        name = d.pop("name", UNSET)

        def _parse_scale(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        scale = _parse_scale(d.pop("scale", UNSET))

        def _parse_one_of_each(data: object) -> Union[None, Unset, bool]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, bool], data)

        one_of_each = _parse_one_of_each(d.pop("one_of_each", UNSET))

        cost_plan_environment_request = cls(
            key=key,
            kind=kind,
            name=name,
            scale=scale,
            one_of_each=one_of_each,
        )

        cost_plan_environment_request.additional_properties = d
        return cost_plan_environment_request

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
