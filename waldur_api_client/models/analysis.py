from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.analysis_availability import AnalysisAvailability
    from ..models.analysis_component import AnalysisComponent
    from ..models.single_point_of_failure import SinglePointOfFailure


T = TypeVar("T", bound="Analysis")


@_attrs_define
class Analysis:
    """
    Attributes:
        components (list['AnalysisComponent']):
        broken_references (list[str]): Names of the references whose component was deleted.
        sites (list[str]):
        components_without_site (list[str]):
        single_points_of_failure (list['SinglePointOfFailure']): Components on the service path with fewer copies than
            required_count + 1, or with every copy in one site.
        single_site (Union[None, str]): The site that holds every component on the service path, when there is one.
        availability (AnalysisAvailability):
    """

    components: list["AnalysisComponent"]
    broken_references: list[str]
    sites: list[str]
    components_without_site: list[str]
    single_points_of_failure: list["SinglePointOfFailure"]
    single_site: Union[None, str]
    availability: "AnalysisAvailability"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        components = []
        for components_item_data in self.components:
            components_item = components_item_data.to_dict()
            components.append(components_item)

        broken_references = self.broken_references

        sites = self.sites

        components_without_site = self.components_without_site

        single_points_of_failure = []
        for single_points_of_failure_item_data in self.single_points_of_failure:
            single_points_of_failure_item = single_points_of_failure_item_data.to_dict()
            single_points_of_failure.append(single_points_of_failure_item)

        single_site: Union[None, str]
        single_site = self.single_site

        availability = self.availability.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "components": components,
                "broken_references": broken_references,
                "sites": sites,
                "components_without_site": components_without_site,
                "single_points_of_failure": single_points_of_failure,
                "single_site": single_site,
                "availability": availability,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.analysis_availability import AnalysisAvailability
        from ..models.analysis_component import AnalysisComponent
        from ..models.single_point_of_failure import SinglePointOfFailure

        d = dict(src_dict)
        components = []
        _components = d.pop("components")
        for components_item_data in _components:
            components_item = AnalysisComponent.from_dict(components_item_data)

            components.append(components_item)

        broken_references = cast(list[str], d.pop("broken_references"))

        sites = cast(list[str], d.pop("sites"))

        components_without_site = cast(list[str], d.pop("components_without_site"))

        single_points_of_failure = []
        _single_points_of_failure = d.pop("single_points_of_failure")
        for single_points_of_failure_item_data in _single_points_of_failure:
            single_points_of_failure_item = SinglePointOfFailure.from_dict(single_points_of_failure_item_data)

            single_points_of_failure.append(single_points_of_failure_item)

        def _parse_single_site(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        single_site = _parse_single_site(d.pop("single_site"))

        availability = AnalysisAvailability.from_dict(d.pop("availability"))

        analysis = cls(
            components=components,
            broken_references=broken_references,
            sites=sites,
            components_without_site=components_without_site,
            single_points_of_failure=single_points_of_failure,
            single_site=single_site,
            availability=availability,
        )

        analysis.additional_properties = d
        return analysis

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
