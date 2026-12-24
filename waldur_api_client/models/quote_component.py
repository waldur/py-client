from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.quote_candidate import QuoteCandidate
    from ..models.quote_component_sizing import QuoteComponentSizing


T = TypeVar("T", bound="QuoteComponent")


@_attrs_define
class QuoteComponent:
    """
    Attributes:
        uuid (str):
        name (str):
        role (str):
        category_uuid (Union[None, str]):
        category_title (Union[None, str]):
        sizing (QuoteComponentSizing):
        count (int):
        candidates (list['QuoteCandidate']):
        chosen_offering_uuid (Union[None, str]):
        monthly (Union[None, str]):
        cheapest_monthly (Union[None, str]):
    """

    uuid: str
    name: str
    role: str
    category_uuid: Union[None, str]
    category_title: Union[None, str]
    sizing: "QuoteComponentSizing"
    count: int
    candidates: list["QuoteCandidate"]
    chosen_offering_uuid: Union[None, str]
    monthly: Union[None, str]
    cheapest_monthly: Union[None, str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        role = self.role

        category_uuid: Union[None, str]
        category_uuid = self.category_uuid

        category_title: Union[None, str]
        category_title = self.category_title

        sizing = self.sizing.to_dict()

        count = self.count

        candidates = []
        for candidates_item_data in self.candidates:
            candidates_item = candidates_item_data.to_dict()
            candidates.append(candidates_item)

        chosen_offering_uuid: Union[None, str]
        chosen_offering_uuid = self.chosen_offering_uuid

        monthly: Union[None, str]
        monthly = self.monthly

        cheapest_monthly: Union[None, str]
        cheapest_monthly = self.cheapest_monthly

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
                "role": role,
                "category_uuid": category_uuid,
                "category_title": category_title,
                "sizing": sizing,
                "count": count,
                "candidates": candidates,
                "chosen_offering_uuid": chosen_offering_uuid,
                "monthly": monthly,
                "cheapest_monthly": cheapest_monthly,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.quote_candidate import QuoteCandidate
        from ..models.quote_component_sizing import QuoteComponentSizing

        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        role = d.pop("role")

        def _parse_category_uuid(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        category_uuid = _parse_category_uuid(d.pop("category_uuid"))

        def _parse_category_title(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        category_title = _parse_category_title(d.pop("category_title"))

        sizing = QuoteComponentSizing.from_dict(d.pop("sizing"))

        count = d.pop("count")

        candidates = []
        _candidates = d.pop("candidates")
        for candidates_item_data in _candidates:
            candidates_item = QuoteCandidate.from_dict(candidates_item_data)

            candidates.append(candidates_item)

        def _parse_chosen_offering_uuid(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        chosen_offering_uuid = _parse_chosen_offering_uuid(d.pop("chosen_offering_uuid"))

        def _parse_monthly(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        monthly = _parse_monthly(d.pop("monthly"))

        def _parse_cheapest_monthly(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        cheapest_monthly = _parse_cheapest_monthly(d.pop("cheapest_monthly"))

        quote_component = cls(
            uuid=uuid,
            name=name,
            role=role,
            category_uuid=category_uuid,
            category_title=category_title,
            sizing=sizing,
            count=count,
            candidates=candidates,
            chosen_offering_uuid=chosen_offering_uuid,
            monthly=monthly,
            cheapest_monthly=cheapest_monthly,
        )

        quote_component.additional_properties = d
        return quote_component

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
