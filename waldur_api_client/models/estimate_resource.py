from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.estimate_component_ref import EstimateComponentRef
    from ..models.estimate_resource_changed_limits import EstimateResourceChangedLimits
    from ..models.estimate_resource_limits import EstimateResourceLimits
    from ..models.estimate_resource_price import EstimateResourcePrice
    from ..models.estimate_usage_component import EstimateUsageComponent


T = TypeVar("T", bound="EstimateResource")


@_attrs_define
class EstimateResource:
    """
    Attributes:
        uuid (Union[None, str]): Null for a resource the changes add.
        change_index (Union[None, int]): For an added resource, the position of its change.
        name (str):
        project_uuid (Union[None, str]):
        project_name (str):
        component_uuid (Union[None, str]): The first of the components the resource is bound to.
        component_name (str):
        components (list['EstimateComponentRef']): Every component of the infosystem the resource is bound to, or the
            planned component an addition comes from.
        offering_uuid (Union[None, str]):
        offering_name (str):
        offering_type (str):
        plan_uuid (Union[None, str]):
        plan_name (str):
        plan_unit (str):
        changed_plan_uuid (Union[None, str]):
        changed_plan_name (str):
        changed_plan_unit (str):
        limits (EstimateResourceLimits):
        changed_limits (EstimateResourceChangedLimits):
        current (str): Recurring monthly cost now.
        changed (str): Recurring monthly cost after the changes.
        difference (str):
        status (str): One of unchanged, resized, switched, removed, added.
        unpriced (bool): The plan has no priced recurring component: the resource costs nothing a month as far as the
            plan says.
        usage_components (list['EstimateUsageComponent']): Priced usage-based components, which are not estimated.
        prices (list['EstimateResourcePrice']): Per component of the plan: unit price and monthly cost.
    """

    uuid: Union[None, str]
    change_index: Union[None, int]
    name: str
    project_uuid: Union[None, str]
    project_name: str
    component_uuid: Union[None, str]
    component_name: str
    components: list["EstimateComponentRef"]
    offering_uuid: Union[None, str]
    offering_name: str
    offering_type: str
    plan_uuid: Union[None, str]
    plan_name: str
    plan_unit: str
    changed_plan_uuid: Union[None, str]
    changed_plan_name: str
    changed_plan_unit: str
    limits: "EstimateResourceLimits"
    changed_limits: "EstimateResourceChangedLimits"
    current: str
    changed: str
    difference: str
    status: str
    unpriced: bool
    usage_components: list["EstimateUsageComponent"]
    prices: list["EstimateResourcePrice"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid: Union[None, str]
        uuid = self.uuid

        change_index: Union[None, int]
        change_index = self.change_index

        name = self.name

        project_uuid: Union[None, str]
        project_uuid = self.project_uuid

        project_name = self.project_name

        component_uuid: Union[None, str]
        component_uuid = self.component_uuid

        component_name = self.component_name

        components = []
        for components_item_data in self.components:
            components_item = components_item_data.to_dict()
            components.append(components_item)

        offering_uuid: Union[None, str]
        offering_uuid = self.offering_uuid

        offering_name = self.offering_name

        offering_type = self.offering_type

        plan_uuid: Union[None, str]
        plan_uuid = self.plan_uuid

        plan_name = self.plan_name

        plan_unit = self.plan_unit

        changed_plan_uuid: Union[None, str]
        changed_plan_uuid = self.changed_plan_uuid

        changed_plan_name = self.changed_plan_name

        changed_plan_unit = self.changed_plan_unit

        limits = self.limits.to_dict()

        changed_limits = self.changed_limits.to_dict()

        current = self.current

        changed = self.changed

        difference = self.difference

        status = self.status

        unpriced = self.unpriced

        usage_components = []
        for usage_components_item_data in self.usage_components:
            usage_components_item = usage_components_item_data.to_dict()
            usage_components.append(usage_components_item)

        prices = []
        for prices_item_data in self.prices:
            prices_item = prices_item_data.to_dict()
            prices.append(prices_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "change_index": change_index,
                "name": name,
                "project_uuid": project_uuid,
                "project_name": project_name,
                "component_uuid": component_uuid,
                "component_name": component_name,
                "components": components,
                "offering_uuid": offering_uuid,
                "offering_name": offering_name,
                "offering_type": offering_type,
                "plan_uuid": plan_uuid,
                "plan_name": plan_name,
                "plan_unit": plan_unit,
                "changed_plan_uuid": changed_plan_uuid,
                "changed_plan_name": changed_plan_name,
                "changed_plan_unit": changed_plan_unit,
                "limits": limits,
                "changed_limits": changed_limits,
                "current": current,
                "changed": changed,
                "difference": difference,
                "status": status,
                "unpriced": unpriced,
                "usage_components": usage_components,
                "prices": prices,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.estimate_component_ref import EstimateComponentRef
        from ..models.estimate_resource_changed_limits import EstimateResourceChangedLimits
        from ..models.estimate_resource_limits import EstimateResourceLimits
        from ..models.estimate_resource_price import EstimateResourcePrice
        from ..models.estimate_usage_component import EstimateUsageComponent

        d = dict(src_dict)

        def _parse_uuid(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        uuid = _parse_uuid(d.pop("uuid"))

        def _parse_change_index(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        change_index = _parse_change_index(d.pop("change_index"))

        name = d.pop("name")

        def _parse_project_uuid(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        project_uuid = _parse_project_uuid(d.pop("project_uuid"))

        project_name = d.pop("project_name")

        def _parse_component_uuid(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        component_uuid = _parse_component_uuid(d.pop("component_uuid"))

        component_name = d.pop("component_name")

        components = []
        _components = d.pop("components")
        for components_item_data in _components:
            components_item = EstimateComponentRef.from_dict(components_item_data)

            components.append(components_item)

        def _parse_offering_uuid(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        offering_uuid = _parse_offering_uuid(d.pop("offering_uuid"))

        offering_name = d.pop("offering_name")

        offering_type = d.pop("offering_type")

        def _parse_plan_uuid(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        plan_uuid = _parse_plan_uuid(d.pop("plan_uuid"))

        plan_name = d.pop("plan_name")

        plan_unit = d.pop("plan_unit")

        def _parse_changed_plan_uuid(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        changed_plan_uuid = _parse_changed_plan_uuid(d.pop("changed_plan_uuid"))

        changed_plan_name = d.pop("changed_plan_name")

        changed_plan_unit = d.pop("changed_plan_unit")

        limits = EstimateResourceLimits.from_dict(d.pop("limits"))

        changed_limits = EstimateResourceChangedLimits.from_dict(d.pop("changed_limits"))

        current = d.pop("current")

        changed = d.pop("changed")

        difference = d.pop("difference")

        status = d.pop("status")

        unpriced = d.pop("unpriced")

        usage_components = []
        _usage_components = d.pop("usage_components")
        for usage_components_item_data in _usage_components:
            usage_components_item = EstimateUsageComponent.from_dict(usage_components_item_data)

            usage_components.append(usage_components_item)

        prices = []
        _prices = d.pop("prices")
        for prices_item_data in _prices:
            prices_item = EstimateResourcePrice.from_dict(prices_item_data)

            prices.append(prices_item)

        estimate_resource = cls(
            uuid=uuid,
            change_index=change_index,
            name=name,
            project_uuid=project_uuid,
            project_name=project_name,
            component_uuid=component_uuid,
            component_name=component_name,
            components=components,
            offering_uuid=offering_uuid,
            offering_name=offering_name,
            offering_type=offering_type,
            plan_uuid=plan_uuid,
            plan_name=plan_name,
            plan_unit=plan_unit,
            changed_plan_uuid=changed_plan_uuid,
            changed_plan_name=changed_plan_name,
            changed_plan_unit=changed_plan_unit,
            limits=limits,
            changed_limits=changed_limits,
            current=current,
            changed=changed,
            difference=difference,
            status=status,
            unpriced=unpriced,
            usage_components=usage_components,
            prices=prices,
        )

        estimate_resource.additional_properties = d
        return estimate_resource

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
