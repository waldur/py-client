from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.availability_method_enum import AvailabilityMethodEnum
from ..models.availability_status_enum import AvailabilityStatusEnum

if TYPE_CHECKING:
    from ..models.availability_component import AvailabilityComponent
    from ..models.availability_downtime import AvailabilityDowntime
    from ..models.availability_excluded import AvailabilityExcluded
    from ..models.availability_missing_promise import AvailabilityMissingPromise
    from ..models.availability_operator_access import AvailabilityOperatorAccess
    from ..models.availability_site_factor import AvailabilitySiteFactor


T = TypeVar("T", bound="AnalysisAvailability")


@_attrs_define
class AnalysisAvailability:
    """
    Attributes:
        status (AvailabilityStatusEnum):
        value (Union[None, float]): The service's availability, 0..1, when every component on the path is known. A site
            shared by components counts once.
        at_most (Union[None, float]): When partial: the product of the known factors, which the service cannot exceed.
        target (Union[None, float]):
        meets_target (Union[None, bool]):
        downtime (Union['AvailabilityDowntime', None]):
        entry_points (list[str]):
        entry_points_derived (bool):
        limiting_component (Union[None, str]): The component on the path with the lowest pool_value.
        limiting_site (Union[None, str]): A site whose own availability is lower than every pool on the path, when there
            is one.
        sites (list['AvailabilitySiteFactor']): The sites the service figure counts, each once, with their factors below
            1.
        method (AvailabilityMethodEnum):
        components (list['AvailabilityComponent']):
        path (list[str]):
        excluded (list['AvailabilityExcluded']):
        operator_access (Union['AvailabilityOperatorAccess', None]):
        missing_promises (list['AvailabilityMissingPromise']):
    """

    status: AvailabilityStatusEnum
    value: Union[None, float]
    at_most: Union[None, float]
    target: Union[None, float]
    meets_target: Union[None, bool]
    downtime: Union["AvailabilityDowntime", None]
    entry_points: list[str]
    entry_points_derived: bool
    limiting_component: Union[None, str]
    limiting_site: Union[None, str]
    sites: list["AvailabilitySiteFactor"]
    method: AvailabilityMethodEnum
    components: list["AvailabilityComponent"]
    path: list[str]
    excluded: list["AvailabilityExcluded"]
    operator_access: Union["AvailabilityOperatorAccess", None]
    missing_promises: list["AvailabilityMissingPromise"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.availability_downtime import AvailabilityDowntime
        from ..models.availability_operator_access import AvailabilityOperatorAccess

        status = self.status.value

        value: Union[None, float]
        value = self.value

        at_most: Union[None, float]
        at_most = self.at_most

        target: Union[None, float]
        target = self.target

        meets_target: Union[None, bool]
        meets_target = self.meets_target

        downtime: Union[None, dict[str, Any]]
        if isinstance(self.downtime, AvailabilityDowntime):
            downtime = self.downtime.to_dict()
        else:
            downtime = self.downtime

        entry_points = self.entry_points

        entry_points_derived = self.entry_points_derived

        limiting_component: Union[None, str]
        limiting_component = self.limiting_component

        limiting_site: Union[None, str]
        limiting_site = self.limiting_site

        sites = []
        for sites_item_data in self.sites:
            sites_item = sites_item_data.to_dict()
            sites.append(sites_item)

        method = self.method.value

        components = []
        for components_item_data in self.components:
            components_item = components_item_data.to_dict()
            components.append(components_item)

        path = self.path

        excluded = []
        for excluded_item_data in self.excluded:
            excluded_item = excluded_item_data.to_dict()
            excluded.append(excluded_item)

        operator_access: Union[None, dict[str, Any]]
        if isinstance(self.operator_access, AvailabilityOperatorAccess):
            operator_access = self.operator_access.to_dict()
        else:
            operator_access = self.operator_access

        missing_promises = []
        for missing_promises_item_data in self.missing_promises:
            missing_promises_item = missing_promises_item_data.to_dict()
            missing_promises.append(missing_promises_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
                "value": value,
                "at_most": at_most,
                "target": target,
                "meets_target": meets_target,
                "downtime": downtime,
                "entry_points": entry_points,
                "entry_points_derived": entry_points_derived,
                "limiting_component": limiting_component,
                "limiting_site": limiting_site,
                "sites": sites,
                "method": method,
                "components": components,
                "path": path,
                "excluded": excluded,
                "operator_access": operator_access,
                "missing_promises": missing_promises,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.availability_component import AvailabilityComponent
        from ..models.availability_downtime import AvailabilityDowntime
        from ..models.availability_excluded import AvailabilityExcluded
        from ..models.availability_missing_promise import AvailabilityMissingPromise
        from ..models.availability_operator_access import AvailabilityOperatorAccess
        from ..models.availability_site_factor import AvailabilitySiteFactor

        d = dict(src_dict)
        status = AvailabilityStatusEnum(d.pop("status"))

        def _parse_value(data: object) -> Union[None, float]:
            if data is None:
                return data
            return cast(Union[None, float], data)

        value = _parse_value(d.pop("value"))

        def _parse_at_most(data: object) -> Union[None, float]:
            if data is None:
                return data
            return cast(Union[None, float], data)

        at_most = _parse_at_most(d.pop("at_most"))

        def _parse_target(data: object) -> Union[None, float]:
            if data is None:
                return data
            return cast(Union[None, float], data)

        target = _parse_target(d.pop("target"))

        def _parse_meets_target(data: object) -> Union[None, bool]:
            if data is None:
                return data
            return cast(Union[None, bool], data)

        meets_target = _parse_meets_target(d.pop("meets_target"))

        def _parse_downtime(data: object) -> Union["AvailabilityDowntime", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                downtime_type_1 = AvailabilityDowntime.from_dict(data)

                return downtime_type_1
            except:  # noqa: E722
                pass
            return cast(Union["AvailabilityDowntime", None], data)

        downtime = _parse_downtime(d.pop("downtime"))

        entry_points = cast(list[str], d.pop("entry_points"))

        entry_points_derived = d.pop("entry_points_derived")

        def _parse_limiting_component(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        limiting_component = _parse_limiting_component(d.pop("limiting_component"))

        def _parse_limiting_site(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        limiting_site = _parse_limiting_site(d.pop("limiting_site"))

        sites = []
        _sites = d.pop("sites")
        for sites_item_data in _sites:
            sites_item = AvailabilitySiteFactor.from_dict(sites_item_data)

            sites.append(sites_item)

        method = AvailabilityMethodEnum(d.pop("method"))

        components = []
        _components = d.pop("components")
        for components_item_data in _components:
            components_item = AvailabilityComponent.from_dict(components_item_data)

            components.append(components_item)

        path = cast(list[str], d.pop("path"))

        excluded = []
        _excluded = d.pop("excluded")
        for excluded_item_data in _excluded:
            excluded_item = AvailabilityExcluded.from_dict(excluded_item_data)

            excluded.append(excluded_item)

        def _parse_operator_access(data: object) -> Union["AvailabilityOperatorAccess", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                operator_access_type_1 = AvailabilityOperatorAccess.from_dict(data)

                return operator_access_type_1
            except:  # noqa: E722
                pass
            return cast(Union["AvailabilityOperatorAccess", None], data)

        operator_access = _parse_operator_access(d.pop("operator_access"))

        missing_promises = []
        _missing_promises = d.pop("missing_promises")
        for missing_promises_item_data in _missing_promises:
            missing_promises_item = AvailabilityMissingPromise.from_dict(missing_promises_item_data)

            missing_promises.append(missing_promises_item)

        analysis_availability = cls(
            status=status,
            value=value,
            at_most=at_most,
            target=target,
            meets_target=meets_target,
            downtime=downtime,
            entry_points=entry_points,
            entry_points_derived=entry_points_derived,
            limiting_component=limiting_component,
            limiting_site=limiting_site,
            sites=sites,
            method=method,
            components=components,
            path=path,
            excluded=excluded,
            operator_access=operator_access,
            missing_promises=missing_promises,
        )

        analysis_availability.additional_properties = d
        return analysis_availability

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
