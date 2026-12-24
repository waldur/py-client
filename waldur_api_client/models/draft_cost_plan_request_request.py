from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.tier_enum import TierEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cost_plan_environment_request import CostPlanEnvironmentRequest
    from ..models.draft_component_request import DraftComponentRequest
    from ..models.draft_cost_plan_request_request_choices import DraftCostPlanRequestRequestChoices
    from ..models.draft_cost_plan_request_request_excluded import DraftCostPlanRequestRequestExcluded
    from ..models.service_item_request import ServiceItemRequest


T = TypeVar("T", bound="DraftCostPlanRequestRequest")


@_attrs_define
class DraftCostPlanRequestRequest:
    """
    Attributes:
        components (list['DraftComponentRequest']):
        customer (Union[None, UUID, Unset]): Price for this organization: only the plans it may order, at their own
            prices, before its discounts and credit. Without it, the list prices of the offerings every organization may
            order.
        project (Union[None, UUID, Unset]): Where the resources would be ordered; the first project of the organization
            if empty.
        tier (Union[Unset, TierEnum]):  Default: TierEnum.MEDIUM.
        choices (Union[Unset, DraftCostPlanRequestRequestChoices]): The offering uuid to use, by template component
            uuid.
        platform (Union[None, UUID, Unset]): The category of the runtime platform the compute functions run on, one of
            the platforms listed; as the template names if empty.
        services (Union[Unset, list['ServiceItemRequest']]): Services ordered with the infosystem, priced beside it.
        environments (Union[Unset, list['CostPlanEnvironmentRequest']]): The environments to price, in order; at least
            one of kind production, whose offerings the others use.
        excluded (Union[Unset, DraftCostPlanRequestRequestExcluded]): Template component uuids left out of a phase, by
            environment kind (test, staging, production).
    """

    components: list["DraftComponentRequest"]
    customer: Union[None, UUID, Unset] = UNSET
    project: Union[None, UUID, Unset] = UNSET
    tier: Union[Unset, TierEnum] = TierEnum.MEDIUM
    choices: Union[Unset, "DraftCostPlanRequestRequestChoices"] = UNSET
    platform: Union[None, UUID, Unset] = UNSET
    services: Union[Unset, list["ServiceItemRequest"]] = UNSET
    environments: Union[Unset, list["CostPlanEnvironmentRequest"]] = UNSET
    excluded: Union[Unset, "DraftCostPlanRequestRequestExcluded"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        components = []
        for components_item_data in self.components:
            components_item = components_item_data.to_dict()
            components.append(components_item)

        customer: Union[None, Unset, str]
        if isinstance(self.customer, Unset):
            customer = UNSET
        elif isinstance(self.customer, UUID):
            customer = str(self.customer)
        else:
            customer = self.customer

        project: Union[None, Unset, str]
        if isinstance(self.project, Unset):
            project = UNSET
        elif isinstance(self.project, UUID):
            project = str(self.project)
        else:
            project = self.project

        tier: Union[Unset, str] = UNSET
        if not isinstance(self.tier, Unset):
            tier = self.tier.value

        choices: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.choices, Unset):
            choices = self.choices.to_dict()

        platform: Union[None, Unset, str]
        if isinstance(self.platform, Unset):
            platform = UNSET
        elif isinstance(self.platform, UUID):
            platform = str(self.platform)
        else:
            platform = self.platform

        services: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.services, Unset):
            services = []
            for services_item_data in self.services:
                services_item = services_item_data.to_dict()
                services.append(services_item)

        environments: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.environments, Unset):
            environments = []
            for environments_item_data in self.environments:
                environments_item = environments_item_data.to_dict()
                environments.append(environments_item)

        excluded: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.excluded, Unset):
            excluded = self.excluded.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "components": components,
            }
        )
        if customer is not UNSET:
            field_dict["customer"] = customer
        if project is not UNSET:
            field_dict["project"] = project
        if tier is not UNSET:
            field_dict["tier"] = tier
        if choices is not UNSET:
            field_dict["choices"] = choices
        if platform is not UNSET:
            field_dict["platform"] = platform
        if services is not UNSET:
            field_dict["services"] = services
        if environments is not UNSET:
            field_dict["environments"] = environments
        if excluded is not UNSET:
            field_dict["excluded"] = excluded

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.cost_plan_environment_request import CostPlanEnvironmentRequest
        from ..models.draft_component_request import DraftComponentRequest
        from ..models.draft_cost_plan_request_request_choices import DraftCostPlanRequestRequestChoices
        from ..models.draft_cost_plan_request_request_excluded import DraftCostPlanRequestRequestExcluded
        from ..models.service_item_request import ServiceItemRequest

        d = dict(src_dict)
        components = []
        _components = d.pop("components")
        for components_item_data in _components:
            components_item = DraftComponentRequest.from_dict(components_item_data)

            components.append(components_item)

        def _parse_customer(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                customer_type_0 = UUID(data)

                return customer_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        customer = _parse_customer(d.pop("customer", UNSET))

        def _parse_project(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                project_type_0 = UUID(data)

                return project_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        project = _parse_project(d.pop("project", UNSET))

        _tier = d.pop("tier", UNSET)
        tier: Union[Unset, TierEnum]
        if isinstance(_tier, Unset):
            tier = UNSET
        else:
            tier = TierEnum(_tier)

        _choices = d.pop("choices", UNSET)
        choices: Union[Unset, DraftCostPlanRequestRequestChoices]
        if isinstance(_choices, Unset):
            choices = UNSET
        else:
            choices = DraftCostPlanRequestRequestChoices.from_dict(_choices)

        def _parse_platform(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                platform_type_0 = UUID(data)

                return platform_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        platform = _parse_platform(d.pop("platform", UNSET))

        services = []
        _services = d.pop("services", UNSET)
        for services_item_data in _services or []:
            services_item = ServiceItemRequest.from_dict(services_item_data)

            services.append(services_item)

        environments = []
        _environments = d.pop("environments", UNSET)
        for environments_item_data in _environments or []:
            environments_item = CostPlanEnvironmentRequest.from_dict(environments_item_data)

            environments.append(environments_item)

        _excluded = d.pop("excluded", UNSET)
        excluded: Union[Unset, DraftCostPlanRequestRequestExcluded]
        if isinstance(_excluded, Unset):
            excluded = UNSET
        else:
            excluded = DraftCostPlanRequestRequestExcluded.from_dict(_excluded)

        draft_cost_plan_request_request = cls(
            components=components,
            customer=customer,
            project=project,
            tier=tier,
            choices=choices,
            platform=platform,
            services=services,
            environments=environments,
            excluded=excluded,
        )

        draft_cost_plan_request_request.additional_properties = d
        return draft_cost_plan_request_request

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
