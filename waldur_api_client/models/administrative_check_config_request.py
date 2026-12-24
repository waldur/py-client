from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.administrative_check_config_request_params import AdministrativeCheckConfigRequestParams


T = TypeVar("T", bound="AdministrativeCheckConfigRequest")


@_attrs_define
class AdministrativeCheckConfigRequest:
    """
    Attributes:
        key (str): Key of the check, one of administrative_check_catalog.
        params (Union[Unset, AdministrativeCheckConfigRequestParams]): The check's parameters, as its params_schema
            describes them.
    """

    key: str
    params: Union[Unset, "AdministrativeCheckConfigRequestParams"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        params: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.params, Unset):
            params = self.params.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
            }
        )
        if params is not UNSET:
            field_dict["params"] = params

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.administrative_check_config_request_params import AdministrativeCheckConfigRequestParams

        d = dict(src_dict)
        key = d.pop("key")

        _params = d.pop("params", UNSET)
        params: Union[Unset, AdministrativeCheckConfigRequestParams]
        if isinstance(_params, Unset):
            params = UNSET
        else:
            params = AdministrativeCheckConfigRequestParams.from_dict(_params)

        administrative_check_config_request = cls(
            key=key,
            params=params,
        )

        administrative_check_config_request.additional_properties = d
        return administrative_check_config_request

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
