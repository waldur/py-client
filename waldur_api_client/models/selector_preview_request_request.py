from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.selector_preview_request_request_selector_type_0 import SelectorPreviewRequestRequestSelectorType0


T = TypeVar("T", bound="SelectorPreviewRequestRequest")


@_attrs_define
class SelectorPreviewRequestRequest:
    """
    Attributes:
        selector (Union['SelectorPreviewRequestRequestSelectorType0', None]): The selector to try, as a component takes
            it; empty or null selects nothing.
        component (Union[None, UUID, Unset]): A component of the infosystem whose selector would change: its live
            bindings are compared with what the selector picks.
    """

    selector: Union["SelectorPreviewRequestRequestSelectorType0", None]
    component: Union[None, UUID, Unset] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.selector_preview_request_request_selector_type_0 import SelectorPreviewRequestRequestSelectorType0

        selector: Union[None, dict[str, Any]]
        if isinstance(self.selector, SelectorPreviewRequestRequestSelectorType0):
            selector = self.selector.to_dict()
        else:
            selector = self.selector

        component: Union[None, Unset, str]
        if isinstance(self.component, Unset):
            component = UNSET
        elif isinstance(self.component, UUID):
            component = str(self.component)
        else:
            component = self.component

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "selector": selector,
            }
        )
        if component is not UNSET:
            field_dict["component"] = component

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.selector_preview_request_request_selector_type_0 import SelectorPreviewRequestRequestSelectorType0

        d = dict(src_dict)

        def _parse_selector(data: object) -> Union["SelectorPreviewRequestRequestSelectorType0", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                selector_type_0 = SelectorPreviewRequestRequestSelectorType0.from_dict(data)

                return selector_type_0
            except:  # noqa: E722
                pass
            return cast(Union["SelectorPreviewRequestRequestSelectorType0", None], data)

        selector = _parse_selector(d.pop("selector"))

        def _parse_component(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                component_type_0 = UUID(data)

                return component_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        component = _parse_component(d.pop("component", UNSET))

        selector_preview_request_request = cls(
            selector=selector,
            component=component,
        )

        selector_preview_request_request.additional_properties = d
        return selector_preview_request_request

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
