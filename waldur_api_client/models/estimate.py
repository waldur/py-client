from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.estimate_included import EstimateIncluded
    from ..models.estimate_line import EstimateLine
    from ..models.estimate_not_estimated import EstimateNotEstimated
    from ..models.estimate_one_off_line import EstimateOneOffLine
    from ..models.estimate_resource import EstimateResource
    from ..models.estimate_shared import EstimateShared
    from ..models.estimate_total import EstimateTotal


T = TypeVar("T", bound="Estimate")


@_attrs_define
class Estimate:
    """
    Attributes:
        year (int):
        month (int):
        monthly (Union['EstimateTotal', None]): Recurring cost of the whole organization in the month. Null for a user
            who holds no role in the organization itself, only in some of its projects: the totals cover the whole
            organization.
        yearly (Union['EstimateTotal', None]): Recurring cost of the whole organization over a year. Null for a user who
            holds no role in the organization itself, only in some of its projects: the totals cover the whole organization.
        one_off (str): The sum of one_off_lines.
        environment_current_monthly (Union[None, str]): The current monthly cost of the infosystem's bound resources.
            Null for a user who holds no role in the organization itself while some of those resources are in projects they
            have no role in.
        environment_monthly (Union['EstimateTotal', None]): Recurring monthly cost of the infosystem's bound resources
            and of the resources the changes add, before and after. Null as environment_current_monthly is.
        environment_yearly (Union['EstimateTotal', None]): The same resources' recurring cost over a year, scaled as
            yearly is. Null as environment_current_monthly is.
        other_resources_monthly_difference (Union[None, str]): How the changes move the monthly cost of the
            organization's other resources, through volume discounts they share. Null for a user who holds no role in the
            organization itself, only in some of its projects: the totals cover the whole organization.
        resources (list['EstimateResource']): One entry per resource bound to the infosystem and per resource the
            changes add. For a user who holds no role in the organization itself, only the resources of their projects, and
            none of components whose connections are hidden from them.
        lines (list['EstimateLine']): Recurring cost per resource and component, before and after. For a user who holds
            no role in the organization itself, only the resources of their projects.
        one_off_lines (list['EstimateOneOffLine']):
        not_estimated (list['EstimateNotEstimated']):
        included (list['EstimateIncluded']): The infosystem's references, which cost nothing here: the referenced
            component is priced in the infosystem that owns it.
        shared (list['EstimateShared']): The infosystem's components that other infosystems refer to. Their cost is
            counted here only.
    """

    year: int
    month: int
    monthly: Union["EstimateTotal", None]
    yearly: Union["EstimateTotal", None]
    one_off: str
    environment_current_monthly: Union[None, str]
    environment_monthly: Union["EstimateTotal", None]
    environment_yearly: Union["EstimateTotal", None]
    other_resources_monthly_difference: Union[None, str]
    resources: list["EstimateResource"]
    lines: list["EstimateLine"]
    one_off_lines: list["EstimateOneOffLine"]
    not_estimated: list["EstimateNotEstimated"]
    included: list["EstimateIncluded"]
    shared: list["EstimateShared"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.estimate_total import EstimateTotal

        year = self.year

        month = self.month

        monthly: Union[None, dict[str, Any]]
        if isinstance(self.monthly, EstimateTotal):
            monthly = self.monthly.to_dict()
        else:
            monthly = self.monthly

        yearly: Union[None, dict[str, Any]]
        if isinstance(self.yearly, EstimateTotal):
            yearly = self.yearly.to_dict()
        else:
            yearly = self.yearly

        one_off = self.one_off

        environment_current_monthly: Union[None, str]
        environment_current_monthly = self.environment_current_monthly

        environment_monthly: Union[None, dict[str, Any]]
        if isinstance(self.environment_monthly, EstimateTotal):
            environment_monthly = self.environment_monthly.to_dict()
        else:
            environment_monthly = self.environment_monthly

        environment_yearly: Union[None, dict[str, Any]]
        if isinstance(self.environment_yearly, EstimateTotal):
            environment_yearly = self.environment_yearly.to_dict()
        else:
            environment_yearly = self.environment_yearly

        other_resources_monthly_difference: Union[None, str]
        other_resources_monthly_difference = self.other_resources_monthly_difference

        resources = []
        for resources_item_data in self.resources:
            resources_item = resources_item_data.to_dict()
            resources.append(resources_item)

        lines = []
        for lines_item_data in self.lines:
            lines_item = lines_item_data.to_dict()
            lines.append(lines_item)

        one_off_lines = []
        for one_off_lines_item_data in self.one_off_lines:
            one_off_lines_item = one_off_lines_item_data.to_dict()
            one_off_lines.append(one_off_lines_item)

        not_estimated = []
        for not_estimated_item_data in self.not_estimated:
            not_estimated_item = not_estimated_item_data.to_dict()
            not_estimated.append(not_estimated_item)

        included = []
        for included_item_data in self.included:
            included_item = included_item_data.to_dict()
            included.append(included_item)

        shared = []
        for shared_item_data in self.shared:
            shared_item = shared_item_data.to_dict()
            shared.append(shared_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "year": year,
                "month": month,
                "monthly": monthly,
                "yearly": yearly,
                "one_off": one_off,
                "environment_current_monthly": environment_current_monthly,
                "environment_monthly": environment_monthly,
                "environment_yearly": environment_yearly,
                "other_resources_monthly_difference": other_resources_monthly_difference,
                "resources": resources,
                "lines": lines,
                "one_off_lines": one_off_lines,
                "not_estimated": not_estimated,
                "included": included,
                "shared": shared,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.estimate_included import EstimateIncluded
        from ..models.estimate_line import EstimateLine
        from ..models.estimate_not_estimated import EstimateNotEstimated
        from ..models.estimate_one_off_line import EstimateOneOffLine
        from ..models.estimate_resource import EstimateResource
        from ..models.estimate_shared import EstimateShared
        from ..models.estimate_total import EstimateTotal

        d = dict(src_dict)
        year = d.pop("year")

        month = d.pop("month")

        def _parse_monthly(data: object) -> Union["EstimateTotal", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                monthly_type_1 = EstimateTotal.from_dict(data)

                return monthly_type_1
            except:  # noqa: E722
                pass
            return cast(Union["EstimateTotal", None], data)

        monthly = _parse_monthly(d.pop("monthly"))

        def _parse_yearly(data: object) -> Union["EstimateTotal", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                yearly_type_1 = EstimateTotal.from_dict(data)

                return yearly_type_1
            except:  # noqa: E722
                pass
            return cast(Union["EstimateTotal", None], data)

        yearly = _parse_yearly(d.pop("yearly"))

        one_off = d.pop("one_off")

        def _parse_environment_current_monthly(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        environment_current_monthly = _parse_environment_current_monthly(d.pop("environment_current_monthly"))

        def _parse_environment_monthly(data: object) -> Union["EstimateTotal", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                environment_monthly_type_1 = EstimateTotal.from_dict(data)

                return environment_monthly_type_1
            except:  # noqa: E722
                pass
            return cast(Union["EstimateTotal", None], data)

        environment_monthly = _parse_environment_monthly(d.pop("environment_monthly"))

        def _parse_environment_yearly(data: object) -> Union["EstimateTotal", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                environment_yearly_type_1 = EstimateTotal.from_dict(data)

                return environment_yearly_type_1
            except:  # noqa: E722
                pass
            return cast(Union["EstimateTotal", None], data)

        environment_yearly = _parse_environment_yearly(d.pop("environment_yearly"))

        def _parse_other_resources_monthly_difference(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        other_resources_monthly_difference = _parse_other_resources_monthly_difference(
            d.pop("other_resources_monthly_difference")
        )

        resources = []
        _resources = d.pop("resources")
        for resources_item_data in _resources:
            resources_item = EstimateResource.from_dict(resources_item_data)

            resources.append(resources_item)

        lines = []
        _lines = d.pop("lines")
        for lines_item_data in _lines:
            lines_item = EstimateLine.from_dict(lines_item_data)

            lines.append(lines_item)

        one_off_lines = []
        _one_off_lines = d.pop("one_off_lines")
        for one_off_lines_item_data in _one_off_lines:
            one_off_lines_item = EstimateOneOffLine.from_dict(one_off_lines_item_data)

            one_off_lines.append(one_off_lines_item)

        not_estimated = []
        _not_estimated = d.pop("not_estimated")
        for not_estimated_item_data in _not_estimated:
            not_estimated_item = EstimateNotEstimated.from_dict(not_estimated_item_data)

            not_estimated.append(not_estimated_item)

        included = []
        _included = d.pop("included")
        for included_item_data in _included:
            included_item = EstimateIncluded.from_dict(included_item_data)

            included.append(included_item)

        shared = []
        _shared = d.pop("shared")
        for shared_item_data in _shared:
            shared_item = EstimateShared.from_dict(shared_item_data)

            shared.append(shared_item)

        estimate = cls(
            year=year,
            month=month,
            monthly=monthly,
            yearly=yearly,
            one_off=one_off,
            environment_current_monthly=environment_current_monthly,
            environment_monthly=environment_monthly,
            environment_yearly=environment_yearly,
            other_resources_monthly_difference=other_resources_monthly_difference,
            resources=resources,
            lines=lines,
            one_off_lines=one_off_lines,
            not_estimated=not_estimated,
            included=included,
            shared=shared,
        )

        estimate.additional_properties = d
        return estimate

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
