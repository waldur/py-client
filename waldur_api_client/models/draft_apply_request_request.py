from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.environment_kind_enum import EnvironmentKindEnum
from ..models.tier_enum import TierEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.draft_apply_request_request_choices import DraftApplyRequestRequestChoices
    from ..models.draft_component_request import DraftComponentRequest


T = TypeVar("T", bound="DraftApplyRequestRequest")


@_attrs_define
class DraftApplyRequestRequest:
    """
    Attributes:
        components (list['DraftComponentRequest']):
        customer (Union[Unset, UUID]):
        project (Union[None, UUID, Unset]): Where the resources would be ordered; the first project of the organization
            if empty.
        tier (Union[Unset, TierEnum]):  Default: TierEnum.MEDIUM.
        kind (Union[Unset, EnvironmentKindEnum]):  Default: EnvironmentKindEnum.PRODUCTION.
        choices (Union[Unset, DraftApplyRequestRequestChoices]): The offering uuid to use, by template component uuid.
        scale (Union[None, Unset, str]): The environment's sizing as a share of production's, 1 being the same; the
            environment kind's own if empty.
        one_of_each (Union[None, Unset, bool]): Whether the environment runs one of each function instead of as many as
            production; the environment kind's own if empty.
        platform (Union[None, UUID, Unset]): The category of the runtime platform the compute functions run on, one of
            the platforms listed; as the template names if empty.
        infosystem (Union[None, UUID, Unset]): Adds the environment to this infosystem; a new one is created otherwise.
        name (Union[Unset, str]): The name of the new infosystem.
        environment_name (Union[Unset, str]):
    """

    components: list["DraftComponentRequest"]
    customer: Union[Unset, UUID] = UNSET
    project: Union[None, UUID, Unset] = UNSET
    tier: Union[Unset, TierEnum] = TierEnum.MEDIUM
    kind: Union[Unset, EnvironmentKindEnum] = EnvironmentKindEnum.PRODUCTION
    choices: Union[Unset, "DraftApplyRequestRequestChoices"] = UNSET
    scale: Union[None, Unset, str] = UNSET
    one_of_each: Union[None, Unset, bool] = UNSET
    platform: Union[None, UUID, Unset] = UNSET
    infosystem: Union[None, UUID, Unset] = UNSET
    name: Union[Unset, str] = UNSET
    environment_name: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        components = []
        for components_item_data in self.components:
            components_item = components_item_data.to_dict()
            components.append(components_item)

        customer: Union[Unset, str] = UNSET
        if not isinstance(self.customer, Unset):
            customer = str(self.customer)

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

        kind: Union[Unset, str] = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        choices: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.choices, Unset):
            choices = self.choices.to_dict()

        scale: Union[None, Unset, str]
        if isinstance(self.scale, Unset):
            scale = UNSET
        else:
            scale = self.scale

        one_of_each: Union[None, Unset, bool]
        if isinstance(self.one_of_each, Unset):
            one_of_each = UNSET
        else:
            one_of_each = self.one_of_each

        platform: Union[None, Unset, str]
        if isinstance(self.platform, Unset):
            platform = UNSET
        elif isinstance(self.platform, UUID):
            platform = str(self.platform)
        else:
            platform = self.platform

        infosystem: Union[None, Unset, str]
        if isinstance(self.infosystem, Unset):
            infosystem = UNSET
        elif isinstance(self.infosystem, UUID):
            infosystem = str(self.infosystem)
        else:
            infosystem = self.infosystem

        name = self.name

        environment_name = self.environment_name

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
        if kind is not UNSET:
            field_dict["kind"] = kind
        if choices is not UNSET:
            field_dict["choices"] = choices
        if scale is not UNSET:
            field_dict["scale"] = scale
        if one_of_each is not UNSET:
            field_dict["one_of_each"] = one_of_each
        if platform is not UNSET:
            field_dict["platform"] = platform
        if infosystem is not UNSET:
            field_dict["infosystem"] = infosystem
        if name is not UNSET:
            field_dict["name"] = name
        if environment_name is not UNSET:
            field_dict["environment_name"] = environment_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.draft_apply_request_request_choices import DraftApplyRequestRequestChoices
        from ..models.draft_component_request import DraftComponentRequest

        d = dict(src_dict)
        components = []
        _components = d.pop("components")
        for components_item_data in _components:
            components_item = DraftComponentRequest.from_dict(components_item_data)

            components.append(components_item)

        _customer = d.pop("customer", UNSET)
        customer: Union[Unset, UUID]
        if isinstance(_customer, Unset):
            customer = UNSET
        else:
            customer = UUID(_customer)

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

        _kind = d.pop("kind", UNSET)
        kind: Union[Unset, EnvironmentKindEnum]
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = EnvironmentKindEnum(_kind)

        _choices = d.pop("choices", UNSET)
        choices: Union[Unset, DraftApplyRequestRequestChoices]
        if isinstance(_choices, Unset):
            choices = UNSET
        else:
            choices = DraftApplyRequestRequestChoices.from_dict(_choices)

        def _parse_scale(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        scale = _parse_scale(d.pop("scale", UNSET))

        def _parse_one_of_each(data: object) -> Union[None, Unset, bool]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, bool], data)

        one_of_each = _parse_one_of_each(d.pop("one_of_each", UNSET))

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

        def _parse_infosystem(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                infosystem_type_0 = UUID(data)

                return infosystem_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        infosystem = _parse_infosystem(d.pop("infosystem", UNSET))

        name = d.pop("name", UNSET)

        environment_name = d.pop("environment_name", UNSET)

        draft_apply_request_request = cls(
            components=components,
            customer=customer,
            project=project,
            tier=tier,
            kind=kind,
            choices=choices,
            scale=scale,
            one_of_each=one_of_each,
            platform=platform,
            infosystem=infosystem,
            name=name,
            environment_name=environment_name,
        )

        draft_apply_request_request.additional_properties = d
        return draft_apply_request_request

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
