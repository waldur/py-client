from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.option_visible_if_operator_enum import OptionVisibleIfOperatorEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="OptionVisibleIfRequest")


@_attrs_define
class OptionVisibleIfRequest:
    """
    Attributes:
        field (str): Key of an earlier option whose value controls visibility, or a dotted path to a key inside an
            earlier Kubernetes cluster option, such as k8s_cluster.install_longhorn.
        operator (Union[Unset, OptionVisibleIfOperatorEnum]):
        values (Union[Unset, list[Union[bool, str]]]): The option is shown when the referenced option has one of these
            values. For a multi-select option, when any of its selected values is listed. Required unless the operator is
            not_empty, which does not use them.
    """

    field: str
    operator: Union[Unset, OptionVisibleIfOperatorEnum] = UNSET
    values: Union[Unset, list[Union[bool, str]]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field = self.field

        operator: Union[Unset, str] = UNSET
        if not isinstance(self.operator, Unset):
            operator = self.operator.value

        values: Union[Unset, list[Union[bool, str]]] = UNSET
        if not isinstance(self.values, Unset):
            values = []
            for values_item_data in self.values:
                values_item: Union[bool, str]
                values_item = values_item_data
                values.append(values_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "field": field,
            }
        )
        if operator is not UNSET:
            field_dict["operator"] = operator
        if values is not UNSET:
            field_dict["values"] = values

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        field = d.pop("field")

        _operator = d.pop("operator", UNSET)
        operator: Union[Unset, OptionVisibleIfOperatorEnum]
        if isinstance(_operator, Unset):
            operator = UNSET
        else:
            operator = OptionVisibleIfOperatorEnum(_operator)

        values = []
        _values = d.pop("values", UNSET)
        for values_item_data in _values or []:

            def _parse_values_item(data: object) -> Union[bool, str]:
                return cast(Union[bool, str], data)

            values_item = _parse_values_item(values_item_data)

            values.append(values_item)

        option_visible_if_request = cls(
            field=field,
            operator=operator,
            values=values,
        )

        option_visible_if_request.additional_properties = d
        return option_visible_if_request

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
