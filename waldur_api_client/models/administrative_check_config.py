from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.administrative_check_config_params import AdministrativeCheckConfigParams


T = TypeVar("T", bound="AdministrativeCheckConfig")


@_attrs_define
class AdministrativeCheckConfig:
    """
    Attributes:
        key (Union[Unset, str]): Key of the check, one of administrative_check_catalog.
        params (Union[Unset, AdministrativeCheckConfigParams]): The check's parameters, as its params_schema describes
            them.
    """

    key: Union[Unset, str] = UNSET
    params: Union[Unset, "AdministrativeCheckConfigParams"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        params: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.params, Unset):
            params = self.params.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if key is not UNSET:
            field_dict["key"] = key
        if params is not UNSET:
            field_dict["params"] = params

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.administrative_check_config_params import AdministrativeCheckConfigParams

        d = dict(src_dict)
        key = d.pop("key", UNSET)

        _params = d.pop("params", UNSET)
        params: Union[Unset, AdministrativeCheckConfigParams]
        if isinstance(_params, Unset):
            params = UNSET
        else:
            params = AdministrativeCheckConfigParams.from_dict(_params)

        administrative_check_config = cls(
            key=key,
            params=params,
        )

        administrative_check_config.additional_properties = d
        return administrative_check_config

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
