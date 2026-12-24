from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.tier_enum import TierEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.template_extend_request_request_choices import TemplateExtendRequestRequestChoices


T = TypeVar("T", bound="TemplateExtendRequestRequest")


@_attrs_define
class TemplateExtendRequestRequest:
    """
    Attributes:
        environment (UUID):
        tier (Union[Unset, TierEnum]):  Default: TierEnum.MEDIUM.
        choices (Union[Unset, TemplateExtendRequestRequestChoices]): The offering uuid to use, by template component
            uuid.
        components (Union[Unset, list[str]]): The template component uuids to add; all of them if empty.
    """

    environment: UUID
    tier: Union[Unset, TierEnum] = TierEnum.MEDIUM
    choices: Union[Unset, "TemplateExtendRequestRequestChoices"] = UNSET
    components: Union[Unset, list[str]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        environment = str(self.environment)

        tier: Union[Unset, str] = UNSET
        if not isinstance(self.tier, Unset):
            tier = self.tier.value

        choices: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.choices, Unset):
            choices = self.choices.to_dict()

        components: Union[Unset, list[str]] = UNSET
        if not isinstance(self.components, Unset):
            components = self.components

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "environment": environment,
            }
        )
        if tier is not UNSET:
            field_dict["tier"] = tier
        if choices is not UNSET:
            field_dict["choices"] = choices
        if components is not UNSET:
            field_dict["components"] = components

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.template_extend_request_request_choices import TemplateExtendRequestRequestChoices

        d = dict(src_dict)
        environment = UUID(d.pop("environment"))

        _tier = d.pop("tier", UNSET)
        tier: Union[Unset, TierEnum]
        if isinstance(_tier, Unset):
            tier = UNSET
        else:
            tier = TierEnum(_tier)

        _choices = d.pop("choices", UNSET)
        choices: Union[Unset, TemplateExtendRequestRequestChoices]
        if isinstance(_choices, Unset):
            choices = UNSET
        else:
            choices = TemplateExtendRequestRequestChoices.from_dict(_choices)

        components = cast(list[str], d.pop("components", UNSET))

        template_extend_request_request = cls(
            environment=environment,
            tier=tier,
            choices=choices,
            components=components,
        )

        template_extend_request_request.additional_properties = d
        return template_extend_request_request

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
