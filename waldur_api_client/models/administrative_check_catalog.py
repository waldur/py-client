from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.administrative_check_catalog_params_item import AdministrativeCheckCatalogParamsItem


T = TypeVar("T", bound="AdministrativeCheckCatalog")


@_attrs_define
class AdministrativeCheckCatalog:
    """
    Attributes:
        key (str):
        name (str):
        description (str):
        params (list['AdministrativeCheckCatalogParamsItem']): The parameters the check takes: name, type, required,
            help_text.
    """

    key: str
    name: str
    description: str
    params: list["AdministrativeCheckCatalogParamsItem"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        name = self.name

        description = self.description

        params = []
        for params_item_data in self.params:
            params_item = params_item_data.to_dict()
            params.append(params_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "name": name,
                "description": description,
                "params": params,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.administrative_check_catalog_params_item import AdministrativeCheckCatalogParamsItem

        d = dict(src_dict)
        key = d.pop("key")

        name = d.pop("name")

        description = d.pop("description")

        params = []
        _params = d.pop("params")
        for params_item_data in _params:
            params_item = AdministrativeCheckCatalogParamsItem.from_dict(params_item_data)

            params.append(params_item)

        administrative_check_catalog = cls(
            key=key,
            name=name,
            description=description,
            params=params,
        )

        administrative_check_catalog.additional_properties = d
        return administrative_check_catalog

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
