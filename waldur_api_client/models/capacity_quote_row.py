from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.capacity_quote_row_limits import CapacityQuoteRowLimits


T = TypeVar("T", bound="CapacityQuoteRow")


@_attrs_define
class CapacityQuoteRow:
    """
    Attributes:
        key (str):
        plan_uuid (Union[None, str]):
        plan_name (Union[None, str]):
        limits (CapacityQuoteRowLimits):
        monthly (Union[None, str]):
        fits (bool):
        problem (str):
        usage_components (list[str]):
    """

    key: str
    plan_uuid: Union[None, str]
    plan_name: Union[None, str]
    limits: "CapacityQuoteRowLimits"
    monthly: Union[None, str]
    fits: bool
    problem: str
    usage_components: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        plan_uuid: Union[None, str]
        plan_uuid = self.plan_uuid

        plan_name: Union[None, str]
        plan_name = self.plan_name

        limits = self.limits.to_dict()

        monthly: Union[None, str]
        monthly = self.monthly

        fits = self.fits

        problem = self.problem

        usage_components = self.usage_components

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "plan_uuid": plan_uuid,
                "plan_name": plan_name,
                "limits": limits,
                "monthly": monthly,
                "fits": fits,
                "problem": problem,
                "usage_components": usage_components,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.capacity_quote_row_limits import CapacityQuoteRowLimits

        d = dict(src_dict)
        key = d.pop("key")

        def _parse_plan_uuid(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        plan_uuid = _parse_plan_uuid(d.pop("plan_uuid"))

        def _parse_plan_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        plan_name = _parse_plan_name(d.pop("plan_name"))

        limits = CapacityQuoteRowLimits.from_dict(d.pop("limits"))

        def _parse_monthly(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        monthly = _parse_monthly(d.pop("monthly"))

        fits = d.pop("fits")

        problem = d.pop("problem")

        usage_components = cast(list[str], d.pop("usage_components"))

        capacity_quote_row = cls(
            key=key,
            plan_uuid=plan_uuid,
            plan_name=plan_name,
            limits=limits,
            monthly=monthly,
            fits=fits,
            problem=problem,
            usage_components=usage_components,
        )

        capacity_quote_row.additional_properties = d
        return capacity_quote_row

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
