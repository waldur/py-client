from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.copy_target_plan import CopyTargetPlan


T = TypeVar("T", bound="CopyTarget")


@_attrs_define
class CopyTarget:
    """
    Attributes:
        offering_uuid (str):
        offering_name (str):
        site (str):
        jurisdiction (str):
        same_site (bool): The resource's own offering, or one at its site.
        default_plan_uuid (str):
        plans (list['CopyTargetPlan']):
    """

    offering_uuid: str
    offering_name: str
    site: str
    jurisdiction: str
    same_site: bool
    default_plan_uuid: str
    plans: list["CopyTargetPlan"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        offering_uuid = self.offering_uuid

        offering_name = self.offering_name

        site = self.site

        jurisdiction = self.jurisdiction

        same_site = self.same_site

        default_plan_uuid = self.default_plan_uuid

        plans = []
        for plans_item_data in self.plans:
            plans_item = plans_item_data.to_dict()
            plans.append(plans_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "offering_uuid": offering_uuid,
                "offering_name": offering_name,
                "site": site,
                "jurisdiction": jurisdiction,
                "same_site": same_site,
                "default_plan_uuid": default_plan_uuid,
                "plans": plans,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.copy_target_plan import CopyTargetPlan

        d = dict(src_dict)
        offering_uuid = d.pop("offering_uuid")

        offering_name = d.pop("offering_name")

        site = d.pop("site")

        jurisdiction = d.pop("jurisdiction")

        same_site = d.pop("same_site")

        default_plan_uuid = d.pop("default_plan_uuid")

        plans = []
        _plans = d.pop("plans")
        for plans_item_data in _plans:
            plans_item = CopyTargetPlan.from_dict(plans_item_data)

            plans.append(plans_item)

        copy_target = cls(
            offering_uuid=offering_uuid,
            offering_name=offering_name,
            site=site,
            jurisdiction=jurisdiction,
            same_site=same_site,
            default_plan_uuid=default_plan_uuid,
            plans=plans,
        )

        copy_target.additional_properties = d
        return copy_target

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
