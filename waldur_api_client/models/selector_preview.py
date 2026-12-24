from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.preview_held_resource import PreviewHeldResource
    from ..models.preview_resource import PreviewResource
    from ..models.preview_unbound_resource import PreviewUnboundResource


T = TypeVar("T", bound="SelectorPreview")


@_attrs_define
class SelectorPreview:
    """
    Attributes:
        would_bind (list['PreviewResource']): Selected resources that nothing holds: they would be bound.
        kept (list['PreviewResource']): Selected resources the component holds already.
        would_unbind (list['PreviewUnboundResource']): Resources the component's selector bound that it would no longer
            select. Manual bindings are kept and not listed.
        held_elsewhere (list['PreviewHeldResource']): Selected resources another component holds: they stay with it.
    """

    would_bind: list["PreviewResource"]
    kept: list["PreviewResource"]
    would_unbind: list["PreviewUnboundResource"]
    held_elsewhere: list["PreviewHeldResource"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        would_bind = []
        for would_bind_item_data in self.would_bind:
            would_bind_item = would_bind_item_data.to_dict()
            would_bind.append(would_bind_item)

        kept = []
        for kept_item_data in self.kept:
            kept_item = kept_item_data.to_dict()
            kept.append(kept_item)

        would_unbind = []
        for would_unbind_item_data in self.would_unbind:
            would_unbind_item = would_unbind_item_data.to_dict()
            would_unbind.append(would_unbind_item)

        held_elsewhere = []
        for held_elsewhere_item_data in self.held_elsewhere:
            held_elsewhere_item = held_elsewhere_item_data.to_dict()
            held_elsewhere.append(held_elsewhere_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "would_bind": would_bind,
                "kept": kept,
                "would_unbind": would_unbind,
                "held_elsewhere": held_elsewhere,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.preview_held_resource import PreviewHeldResource
        from ..models.preview_resource import PreviewResource
        from ..models.preview_unbound_resource import PreviewUnboundResource

        d = dict(src_dict)
        would_bind = []
        _would_bind = d.pop("would_bind")
        for would_bind_item_data in _would_bind:
            would_bind_item = PreviewResource.from_dict(would_bind_item_data)

            would_bind.append(would_bind_item)

        kept = []
        _kept = d.pop("kept")
        for kept_item_data in _kept:
            kept_item = PreviewResource.from_dict(kept_item_data)

            kept.append(kept_item)

        would_unbind = []
        _would_unbind = d.pop("would_unbind")
        for would_unbind_item_data in _would_unbind:
            would_unbind_item = PreviewUnboundResource.from_dict(would_unbind_item_data)

            would_unbind.append(would_unbind_item)

        held_elsewhere = []
        _held_elsewhere = d.pop("held_elsewhere")
        for held_elsewhere_item_data in _held_elsewhere:
            held_elsewhere_item = PreviewHeldResource.from_dict(held_elsewhere_item_data)

            held_elsewhere.append(held_elsewhere_item)

        selector_preview = cls(
            would_bind=would_bind,
            kept=kept,
            would_unbind=would_unbind,
            held_elsewhere=held_elsewhere,
        )

        selector_preview.additional_properties = d
        return selector_preview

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
