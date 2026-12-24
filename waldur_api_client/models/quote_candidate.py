from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.quote_candidate_limits import QuoteCandidateLimits


T = TypeVar("T", bound="QuoteCandidate")


@_attrs_define
class QuoteCandidate:
    """
    Attributes:
        offering_uuid (str):
        offering_name (str):
        provider_name (str):
        plan_uuid (Union[None, str]):
        plan_name (Union[None, str]):
        limits (QuoteCandidateLimits):
        unit_monthly (Union[None, str]):
        monthly (Union[None, str]):
        fits (bool):
        problem (str):
        usage_components (list[str]):
    """

    offering_uuid: str
    offering_name: str
    provider_name: str
    plan_uuid: Union[None, str]
    plan_name: Union[None, str]
    limits: "QuoteCandidateLimits"
    unit_monthly: Union[None, str]
    monthly: Union[None, str]
    fits: bool
    problem: str
    usage_components: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        offering_uuid = self.offering_uuid

        offering_name = self.offering_name

        provider_name = self.provider_name

        plan_uuid: Union[None, str]
        plan_uuid = self.plan_uuid

        plan_name: Union[None, str]
        plan_name = self.plan_name

        limits = self.limits.to_dict()

        unit_monthly: Union[None, str]
        unit_monthly = self.unit_monthly

        monthly: Union[None, str]
        monthly = self.monthly

        fits = self.fits

        problem = self.problem

        usage_components = self.usage_components

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "offering_uuid": offering_uuid,
                "offering_name": offering_name,
                "provider_name": provider_name,
                "plan_uuid": plan_uuid,
                "plan_name": plan_name,
                "limits": limits,
                "unit_monthly": unit_monthly,
                "monthly": monthly,
                "fits": fits,
                "problem": problem,
                "usage_components": usage_components,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.quote_candidate_limits import QuoteCandidateLimits

        d = dict(src_dict)
        offering_uuid = d.pop("offering_uuid")

        offering_name = d.pop("offering_name")

        provider_name = d.pop("provider_name")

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

        limits = QuoteCandidateLimits.from_dict(d.pop("limits"))

        def _parse_unit_monthly(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        unit_monthly = _parse_unit_monthly(d.pop("unit_monthly"))

        def _parse_monthly(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        monthly = _parse_monthly(d.pop("monthly"))

        fits = d.pop("fits")

        problem = d.pop("problem")

        usage_components = cast(list[str], d.pop("usage_components"))

        quote_candidate = cls(
            offering_uuid=offering_uuid,
            offering_name=offering_name,
            provider_name=provider_name,
            plan_uuid=plan_uuid,
            plan_name=plan_name,
            limits=limits,
            unit_monthly=unit_monthly,
            monthly=monthly,
            fits=fits,
            problem=problem,
            usage_components=usage_components,
        )

        quote_candidate.additional_properties = d
        return quote_candidate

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
