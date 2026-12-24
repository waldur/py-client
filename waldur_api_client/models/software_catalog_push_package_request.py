from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.software_catalog_push_version_request import SoftwareCatalogPushVersionRequest


T = TypeVar("T", bound="SoftwareCatalogPushPackageRequest")


@_attrs_define
class SoftwareCatalogPushPackageRequest:
    """
    Attributes:
        name (str):
        description (Union[Unset, str]):  Default: ''.
        homepage (Union[Unset, str]): Package homepage. A value that is not a valid URL of at most 200 characters is
            dropped rather than rejecting the push. Default: ''.
        categories (Union[Unset, list[str]]):
        licenses (Union[Unset, list[str]]):
        maintainers (Union[Unset, list[str]]):
        is_extension (Union[Unset, bool]):  Default: False.
        parent_software_names (Union[Unset, list[str]]): Names of the packages of this payload an extension belongs to.
        versions (Union[Unset, list['SoftwareCatalogPushVersionRequest']]):
    """

    name: str
    description: Union[Unset, str] = ""
    homepage: Union[Unset, str] = ""
    categories: Union[Unset, list[str]] = UNSET
    licenses: Union[Unset, list[str]] = UNSET
    maintainers: Union[Unset, list[str]] = UNSET
    is_extension: Union[Unset, bool] = False
    parent_software_names: Union[Unset, list[str]] = UNSET
    versions: Union[Unset, list["SoftwareCatalogPushVersionRequest"]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        homepage = self.homepage

        categories: Union[Unset, list[str]] = UNSET
        if not isinstance(self.categories, Unset):
            categories = self.categories

        licenses: Union[Unset, list[str]] = UNSET
        if not isinstance(self.licenses, Unset):
            licenses = self.licenses

        maintainers: Union[Unset, list[str]] = UNSET
        if not isinstance(self.maintainers, Unset):
            maintainers = self.maintainers

        is_extension = self.is_extension

        parent_software_names: Union[Unset, list[str]] = UNSET
        if not isinstance(self.parent_software_names, Unset):
            parent_software_names = self.parent_software_names

        versions: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.versions, Unset):
            versions = []
            for versions_item_data in self.versions:
                versions_item = versions_item_data.to_dict()
                versions.append(versions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if homepage is not UNSET:
            field_dict["homepage"] = homepage
        if categories is not UNSET:
            field_dict["categories"] = categories
        if licenses is not UNSET:
            field_dict["licenses"] = licenses
        if maintainers is not UNSET:
            field_dict["maintainers"] = maintainers
        if is_extension is not UNSET:
            field_dict["is_extension"] = is_extension
        if parent_software_names is not UNSET:
            field_dict["parent_software_names"] = parent_software_names
        if versions is not UNSET:
            field_dict["versions"] = versions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.software_catalog_push_version_request import SoftwareCatalogPushVersionRequest

        d = dict(src_dict)
        name = d.pop("name")

        description = d.pop("description", UNSET)

        homepage = d.pop("homepage", UNSET)

        categories = cast(list[str], d.pop("categories", UNSET))

        licenses = cast(list[str], d.pop("licenses", UNSET))

        maintainers = cast(list[str], d.pop("maintainers", UNSET))

        is_extension = d.pop("is_extension", UNSET)

        parent_software_names = cast(list[str], d.pop("parent_software_names", UNSET))

        versions = []
        _versions = d.pop("versions", UNSET)
        for versions_item_data in _versions or []:
            versions_item = SoftwareCatalogPushVersionRequest.from_dict(versions_item_data)

            versions.append(versions_item)

        software_catalog_push_package_request = cls(
            name=name,
            description=description,
            homepage=homepage,
            categories=categories,
            licenses=licenses,
            maintainers=maintainers,
            is_extension=is_extension,
            parent_software_names=parent_software_names,
            versions=versions,
        )

        software_catalog_push_package_request.additional_properties = d
        return software_catalog_push_package_request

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
